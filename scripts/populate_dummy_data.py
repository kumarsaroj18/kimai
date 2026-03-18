#!/usr/bin/env python3
"""
Populate Kimai with dummy data for a 100-person company
- 5 customers
- 10 projects (distributed across customers)
- 100 users (10 employees per project on average)
- Realistic timesheet entries for past 3 months
"""

import requests
import random
import os
import sys
import re
import hashlib
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()
sys.stdout.reconfigure(line_buffering=True)

def env_int(name, default):
    """Read an integer env var with a safe fallback."""
    value = os.getenv(name)
    if value is None or value == "":
        return default
    try:
        return int(value)
    except ValueError:
        print(f"Warning: invalid integer for {name}: {value!r}, using {default}")
        return default

# Configuration
BASE_URL = os.getenv("KIMAI_URL", "http://localhost:8080")
API_URL = f"{BASE_URL}/api"
ACCESS_TOKEN = os.getenv("KIMAI_ACCESS_TOKEN", "")
API_TOKEN = os.getenv("KIMAI_API_TOKEN", "")
USERNAME = os.getenv("KIMAI_USERNAME", "admin")
PASSWORD = os.getenv("KIMAI_PASSWORD", "admin123")
DATASET_KEY = os.getenv("KIMAI_DATASET_KEY", "dummy-company")
CUSTOMER_COUNT = env_int("KIMAI_CUSTOMER_COUNT", 5)
PROJECT_COUNT = env_int("KIMAI_PROJECT_COUNT", 10)
USER_COUNT = env_int("KIMAI_USER_COUNT", 100)
TEAM_COUNT = env_int("KIMAI_TEAM_COUNT", 10)
TIMESHEET_USER_COUNT = env_int("KIMAI_TIMESHEET_USER_COUNT", 50)
TIMESHEET_DAY_SPAN = env_int("KIMAI_TIMESHEET_DAY_SPAN", 90)

DATASET_SLUG = re.sub(r"[^a-z0-9]+", "_", DATASET_KEY.lower()).strip("_") or "dummy_company"
DATASET_LABEL = f"[{DATASET_SLUG}]"
SEED = int(hashlib.sha256(DATASET_KEY.encode("utf-8")).hexdigest()[:8], 16)
random.seed(SEED)
fake.seed_instance(SEED)

session = requests.Session()
LEGACY_TOKEN = API_TOKEN or PASSWORD

if ACCESS_TOKEN:
    session.headers.update({
        "Authorization": f"Bearer {ACCESS_TOKEN}"
    })
elif LEGACY_TOKEN:
    session.headers.update({
        "X-AUTH-USER": USERNAME,
        "X-AUTH-TOKEN": LEGACY_TOKEN
    })
else:
    print("Error: no API credentials configured")
    print("Set one of the following:")
    print("  - KIMAI_ACCESS_TOKEN=<bearer token>")
    print("  - KIMAI_API_TOKEN=<legacy api token>")
    print("  - KIMAI_PASSWORD=<legacy api token for the selected user>")
    exit(1)

def api_call(method, endpoint, data=None, params=None):
    """Make API call with error handling"""
    url = f"{API_URL}{endpoint}"
    try:
        if method == "GET":
            resp = session.get(url, params=params)
        elif method == "POST":
            resp = session.post(url, json=data)
        elif method == "PATCH":
            resp = session.patch(url, json=data)
        
        resp.raise_for_status()
        return resp.json() if resp.content else None
    except requests.HTTPError:
        details = ""
        try:
            payload = resp.json()
            if isinstance(payload, dict) and payload.get("message"):
                details = f" - {payload['message']}"
        except ValueError:
            pass
        print(f"Error {method} {endpoint}: HTTP {resp.status_code}{details}")
        return None
    except Exception as e:
        print(f"Error {method} {endpoint}: {e}")
        return None

def verify_api_access():
    """Verify that the configured credentials can access the API."""
    ping = api_call("GET", "/ping")
    if ping != {"message": "pong"}:
        print("Authentication failed.")
        if ACCESS_TOKEN:
            print("The configured bearer token could not access the Kimai API.")
        else:
            print("The configured X-AUTH-USER/X-AUTH-TOKEN credentials could not access the Kimai API.")
            print("Note: Kimai expects an API token here. In this local setup, admin/admin123 works because")
            print("the admin user's legacy API token matches the password, but that is not true in every setup.")
        exit(1)

    print("Authenticated to Kimai API successfully.")

    current_user = api_call("GET", "/users/me")
    if current_user is None:
        print("Warning: /api/users/me is not available on this instance, continuing with /api/ping validation only.")
        return

    username = current_user.get("username", "<unknown>")
    roles = ", ".join(current_user.get("roles", [])) or "<none>"
    print(f"Authenticated as: {username}")
    print(f"User roles: {roles}")

def require_created_entities(entity_name, items):
    """Stop early with a useful message if a prerequisite API step failed."""
    if items:
        return

    print(f"No {entity_name} were created successfully.")
    print("The Kimai API is reachable, but the required endpoint returned errors for every request.")
    print("Please verify the local Kimai HTTP/API stack before retrying.")
    exit(1)

def seeded_faker(offset):
    """Build a deterministic Faker instance for a single entity."""
    local = Faker()
    local.seed_instance(SEED + offset)
    return local

def get_collection(endpoint, params=None):
    """Fetch a collection endpoint and always return a list."""
    result = api_call("GET", endpoint, params=params)
    return result if isinstance(result, list) else []

def find_exact(items, field, value):
    """Return the first item whose field exactly matches the given value."""
    for item in items:
        if item.get(field) == value:
            return item
    return None

def exact_search(endpoint, field, value, params=None):
    """Search a collection endpoint and return an exact match if present."""
    search_params = dict(params or {})
    search_params["term"] = value
    return find_exact(get_collection(endpoint, search_params), field, value)

def customer_payload(index):
    local = seeded_faker(1000 + index)
    return {
        "name": f"{DATASET_LABEL} Customer {index + 1:02d} - {local.company()}",
        "country": local.country_code(),
        "currency": "USD",
        "timezone": "America/New_York",
        "visible": True,
    }

def project_payload(index, customer_id):
    local = seeded_faker(2000 + index)
    return {
        "name": f"{DATASET_LABEL} Project {index + 1:02d} - {local.catch_phrase()}",
        "customer": customer_id,
        "visible": True,
    }

def team_name(index):
    local = seeded_faker(3000 + index)
    return f"{DATASET_LABEL} Team {index + 1:02d} - {local.word().capitalize()}"

def username_for_index(index):
    return f"{DATASET_SLUG}_user_{index + 1:03d}"

def user_role_for_index(index):
    if index >= USER_COUNT - 5:
        return "ROLE_ADMIN"
    if index >= USER_COUNT - 15:
        return "ROLE_TEAMLEAD"
    return "ROLE_USER"

def user_payload(index):
    username = username_for_index(index)
    payload = {
        "username": username,
        "email": f"{username}@example.com",
        "plainPassword": "ChangeMe123!",
        "enabled": True,
        "language": "en",
        "timezone": "UTC",
    }
    role = user_role_for_index(index)
    if role != "ROLE_USER":
        payload["roles"] = [role]
    return payload

def activity_payload(project_id, activity_name):
    return {
        "name": f"{DATASET_LABEL} {activity_name}",
        "project": project_id,
        "visible": True,
    }

def get_or_create_customer(index):
    payload = customer_payload(index)
    existing = exact_search("/customers", "name", payload["name"], {"visible": 3})
    if existing:
        print(f"  Reused: {existing['name']}")
        return existing

    customer = api_call("POST", "/customers", payload)
    if customer:
        print(f"  Created: {customer['name']}")
    return customer

def get_or_create_project(index, customer_id):
    payload = project_payload(index, customer_id)
    existing = exact_search("/projects", "name", payload["name"], {
        "customer": customer_id,
        "visible": 3,
        "ignoreDates": 1,
    })
    if existing:
        print(f"  Reused: {existing['name']}")
        return existing

    project = api_call("POST", "/projects", payload)
    if project:
        print(f"  Created: {project['name']}")
    return project

def get_or_create_activity(project, activity_name):
    payload = activity_payload(project["id"], activity_name)
    existing = exact_search("/activities", "name", payload["name"], {
        "project": project["id"],
        "visible": 3,
    })
    if existing:
        return existing

    return api_call("POST", "/activities", payload)

def get_or_create_user(index):
    payload = user_payload(index)
    existing = exact_search("/users", "username", payload["username"], {"visible": 3})
    if existing:
        return existing

    return api_call("POST", "/users", payload)

def get_team_by_name(name):
    return find_exact(get_collection("/teams"), "name", name)

def get_team_detail(team_id):
    return api_call("GET", f"/teams/{team_id}")

def get_or_create_team(index, team_users):
    name = team_name(index)
    existing = get_team_by_name(name)
    if existing:
        print(f"  Reused: {name}")
        return get_team_detail(existing["id"]) or existing

    team = api_call("POST", "/teams", {
        "name": name,
        "members": [
            {
                "user": team_users[0]["id"],
                "teamlead": True,
            }
        ]
    })
    if team:
        print(f"  Created: {team['name']}")
    return team

def ensure_team_members(team, team_users):
    detail = get_team_detail(team["id"])
    if detail is None:
        return team

    member_ids = {
        member["user"]["id"]
        for member in detail.get("members", [])
        if isinstance(member.get("user"), dict) and member["user"].get("id") is not None
    }
    for user in team_users[1:]:
        if user["id"] not in member_ids:
            api_call("POST", f"/teams/{team['id']}/members/{user['id']}", {})
            member_ids.add(user["id"])

    return get_team_detail(team["id"]) or detail

def ensure_team_access(team, project, project_activities):
    detail = get_team_detail(team["id"])
    if detail is None:
        return

    customer_ids = {item["id"] for item in detail.get("customers", [])}
    project_ids = {item["id"] for item in detail.get("projects", [])}
    activity_ids = {item["id"] for item in detail.get("activities", [])}

    if project["customer"] not in customer_ids:
        api_call("POST", f"/teams/{team['id']}/customers/{project['customer']}", {})
    if project["id"] not in project_ids:
        api_call("POST", f"/teams/{team['id']}/projects/{project['id']}", {})
    for activity in project_activities:
        if activity["id"] not in activity_ids:
            api_call("POST", f"/teams/{team['id']}/activities/{activity['id']}", {})
            activity_ids.add(activity["id"])

def get_existing_timesheet_descriptions(user_id, begin, end):
    descriptions = set()
    page = 1

    while True:
        url = f"{API_URL}/timesheets"
        params = {
            "user": user_id,
            "term": DATASET_LABEL,
            "begin": begin.strftime("%Y-%m-%dT%H:%M:%S"),
            "end": end.strftime("%Y-%m-%dT%H:%M:%S"),
            "page": page,
            "size": 500,
            "order": "ASC",
            "orderBy": "begin",
        }
        resp = session.get(url, params=params)
        resp.raise_for_status()

        data = resp.json() if resp.content else []
        for item in data:
            description = item.get("description")
            if description:
                descriptions.add(description)

        total_pages = int(resp.headers.get("X-Total-Pages", "1"))
        if page >= total_pages:
            break
        page += 1

    return descriptions

verify_api_access()

activity_names = [
    "Development",
    "Testing",
    "Design",
    "Meeting",
    "Documentation",
    "Code Review",
    "Planning",
    "Support",
    "Research",
    "Deployment",
]

# 1. Create or reuse customers
print("Creating customers...")
customers = []
for i in range(CUSTOMER_COUNT):
    customer = get_or_create_customer(i)
    if customer:
        customers.append(customer)

require_created_entities("customers", customers)

# 2. Create or reuse projects
print("\nCreating projects...")
projects = []
for i in range(PROJECT_COUNT):
    customer = customers[i % len(customers)]
    project = get_or_create_project(i, customer["id"])
    if project:
        projects.append(project)

require_created_entities("projects", projects)

# 3. Create or reuse activities
print("\nCreating activities...")
activities = []
activities_by_project = {}
for project in projects:
    project_activities = []
    for name in activity_names:
        activity = get_or_create_activity(project, name)
        if activity:
            activities.append(activity)
            project_activities.append(activity)
    activities_by_project[project["id"]] = project_activities

require_created_entities("activities", activities)

# 4. Create or reuse users
print("\nCreating users...")
users = []
for i in range(USER_COUNT):
    user = get_or_create_user(i)
    if user:
        users.append(user)
        if (i + 1) % 20 == 0:
            print(f"  Processed {i + 1} users...")

require_created_entities("users", users)

# 5. Create or reuse teams
print("\nCreating teams...")
teams = []
for i in range(min(TEAM_COUNT, len(users) // 10)):
    team_users = users[i*10:(i+1)*10]
    if not team_users:
        continue

    team = get_or_create_team(i, team_users)
    if team:
        teams.append(ensure_team_members(team, team_users))

# 6. Grant team access to customers/projects/activities
print("\nGranting team access...")
for i, team in enumerate(teams):
    if i >= len(projects):
        break

    project = projects[i]
    ensure_team_access(team, project, activities_by_project.get(project["id"], []))

# 7. Create deterministic timesheet entries and skip existing ones
print("\nCreating timesheet entries...")
start_date = (datetime.now() - timedelta(days=TIMESHEET_DAY_SPAN)).replace(hour=0, minute=0, second=0, microsecond=0)
end_date = datetime.now().replace(microsecond=0)
timesheet_count = 0

for user_index, user in enumerate(users[:TIMESHEET_USER_COUNT]):
    existing_descriptions = get_existing_timesheet_descriptions(user["id"], start_date, end_date)
    rng = random.Random(SEED + 10000 + user_index)

    for day_offset in range(TIMESHEET_DAY_SPAN):
        work_date = start_date + timedelta(days=day_offset)

        if work_date.weekday() >= 5:
            continue

        if rng.random() > 0.72:
            continue

        for entry_index in range(rng.randint(2, 4)):
            project = projects[rng.randrange(len(projects))]
            project_activities = activities_by_project.get(project["id"], [])
            if not project_activities:
                continue

            activity = project_activities[rng.randrange(len(project_activities))]
            duration = rng.randint(3600, 14400)
            begin = work_date.replace(hour=rng.randint(8, 16), minute=0, second=0, microsecond=0)
            end = begin + timedelta(seconds=duration)
            description = f"{DATASET_LABEL} Timesheet U{user_index + 1:03d} D{day_offset + 1:03d} E{entry_index + 1}"

            if description in existing_descriptions:
                continue

            timesheet = api_call("POST", "/timesheets", {
                "begin": begin.isoformat(timespec="seconds"),
                "end": end.isoformat(timespec="seconds"),
                "project": project["id"],
                "activity": activity["id"],
                "description": description,
                "user": user["id"]
            })

            if timesheet:
                timesheet_count += 1
                existing_descriptions.add(description)
                if timesheet_count % 100 == 0:
                    print(f"  Created {timesheet_count} timesheets...")

# 8. Invoices
print("\nSkipping invoices...")
print("  Invoice creation is not exposed by the current Kimai REST API.")

print("\n✅ Data population complete!")
print(f"Summary:")
print(f"  - Customers: {len(customers)}")
print(f"  - Projects: {len(projects)}")
print(f"  - Activities: {len(activities)}")
print(f"  - Users: {len(users)}")
print(f"  - Teams: {len(teams)}")
print(f"  - Timesheets created this run: {timesheet_count}")
