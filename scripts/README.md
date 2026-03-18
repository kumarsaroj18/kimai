# Dummy Data Population Script

## Overview
Populates Kimai with realistic dummy data for a 100-person company.

## Data Generated
- **5 customers** (companies)
- **10 projects** (distributed across customers)
- **100 activities** (10 per project: Development, Testing, Design, etc.)
- **100 users** (85 regular users, 10 team leads, 5 admins)
- **10 teams** (~10 users per team)
- **~9,000 timesheet entries** (3 months of data, 50 active users)
- **5 invoices** (one per customer)

## Prerequisites

```bash
# Install Python dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Make sure Kimai is running
cd /Users/saroj/workspace/github-personal/kimai

# Run the script
python3 scripts/populate_dummy_data.py
```

## Configuration

Edit the script to customize:
- `BASE_URL`: Kimai instance URL (default: http://localhost:8080)
- `KIMAI_ACCESS_TOKEN`: Preferred Bearer token for API access
- `KIMAI_API_TOKEN`: Legacy API token used with `X-AUTH-USER`
- `USERNAME/PASSWORD`: Default legacy auth values for this local setup (`admin/admin123`)
- `KIMAI_DATASET_KEY`: Stable dataset identifier used for idempotent reruns
- `KIMAI_CUSTOMER_COUNT`, `KIMAI_PROJECT_COUNT`, `KIMAI_USER_COUNT`, `KIMAI_TEAM_COUNT`: Optional smaller test dataset sizes
- `KIMAI_TIMESHEET_USER_COUNT`, `KIMAI_TIMESHEET_DAY_SPAN`: Optional limits for timesheet generation
- Number of users, projects, customers, etc.

## Execution Time

Approximately **5-10 minutes** depending on system performance.

## Notes

- Script uses Kimai REST API
- The local Docker setup accepts `admin/admin123` for the legacy API headers, but other Kimai setups usually require a generated API token or Bearer access token
- The script is idempotent for a given `KIMAI_DATASET_KEY`: rerunning it reuses matching customers, projects, activities, users, teams, and timesheets
- Generates realistic data using Faker library
- Timesheet entries span last 3 months
- Users work 20 days/month, 6-8 hours/day
- Weekends are skipped
- Each user has 2-4 timesheet entries per day
