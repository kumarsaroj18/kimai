# Kimai Technical Architecture Documentation

## Table of Contents

1. [Domain Models](#domain-models)
2. [Core Entities](#core-entities)
3. [REST API Endpoints](#rest-api-endpoints)
4. [Business Workflows](#business-workflows)
5. [Service Layer](#service-layer)
6. [Data Model Relationships](#data-model-relationships)

---

## 1. Domain Models

Kimai is built around time-tracking and project management. The core domain models are:

### 1.1 Time Tracking Domain
- **Timesheet**: Core time entry records
- **Activity**: Tasks or activities that can be tracked
- **Project**: Container for activities
- **Customer**: Client or organization owning projects

### 1.2 User Management Domain
- **User**: System users who track time
- **Team**: Groups of users with shared access
- **TeamMember**: User membership in teams
- **Role**: User roles and permissions
- **RolePermission**: Granular permissions

### 1.3 Financial Domain
- **Invoice**: Generated invoices from timesheets
- **InvoiceTemplate**: Templates for invoice generation
- **Rate**: Pricing rules (Customer, Project, Activity rates)
- **Tax**: Tax configurations

### 1.4 Configuration Domain
- **Configuration**: System-wide settings
- **UserPreference**: User-specific preferences
- **ExportTemplate**: Data export configurations
- **Bookmark**: User bookmarks for quick access

### 1.5 Metadata Domain
- **MetaTableTypeInterface**: Custom fields for entities
- **ActivityMeta, ProjectMeta, CustomerMeta, TimesheetMeta**: Entity-specific metadata
- **Tag**: Categorization tags

---

## 2. Core Entities

### 2.1 Timesheet Entity
**Purpose**: Records time spent on activities

**Key Attributes**:
- `id`: Unique identifier
- `user`: User who created the entry
- `activity`: Activity being tracked
- `project`: Associated project
- `begin`: Start time
- `end`: End time (null for running entries)
- `duration`: Calculated duration in seconds
- `rate`: Hourly rate
- `internalRate`: Internal cost rate
- `fixedRate`: Fixed price for entry
- `hourlyRate`: Calculated hourly rate
- `billable`: Whether entry is billable
- `exported`: Export status
- `description`: Entry description
- `tags`: Associated tags
- `metaFields`: Custom metadata

**Indexes**:
- User + Start time
- Activity
- Date + User
- End time + User + Start time

**Relationships**:
- ManyToOne: User, Activity, Project
- OneToMany: TimesheetMeta
- ManyToMany: Tags

### 2.2 Customer Entity
**Purpose**: Represents clients or organizations

**Key Attributes**:
- `id`: Unique identifier
- `name`: Customer name
- `number`: Customer number
- `company`: Company name
- `contact`: Contact person
- `email`, `phone`, `mobile`, `fax`: Contact details
- `address`, `city`, `country`, `postCode`: Address fields
- `currency`: Default currency
- `timezone`: Customer timezone
- `budget`: Financial budget
- `timeBudget`: Time budget in seconds
- `budgetType`: Budget calculation type
- `visible`: Active status
- `billable`: Default billable status
- `color`: Display color
- `vatId`: VAT identification

**Relationships**:
- OneToMany: Projects, CustomerMeta, CustomerRates, CustomerComments

### 2.3 Project Entity
**Purpose**: Container for activities and time tracking

**Key Attributes**:
- `id`: Unique identifier
- `customer`: Parent customer
- `name`: Project name
- `orderNumber`: Order/PO number
- `orderDate`: Order date
- `start`: Project start date
- `end`: Project end date
- `budget`: Financial budget
- `timeBudget`: Time budget
- `budgetType`: Budget type
- `visible`: Active status
- `billable`: Billable status
- `color`: Display color
- `number`: Project number

**Relationships**:
- ManyToOne: Customer
- OneToMany: Activities, ProjectMeta, ProjectRates, ProjectComments, Timesheets

### 2.4 Activity Entity
**Purpose**: Specific tasks or work types

**Key Attributes**:
- `id`: Unique identifier
- `project`: Parent project (optional - can be global)
- `name`: Activity name
- `comment`: Description
- `visible`: Active status
- `billable`: Billable status
- `budget`: Financial budget
- `timeBudget`: Time budget
- `budgetType`: Budget type
- `color`: Display color
- `number`: Activity number

**Relationships**:
- ManyToOne: Project (nullable)
- OneToMany: Timesheets, ActivityMeta, ActivityRates

### 2.5 User Entity
**Purpose**: System users

**Key Attributes**:
- `id`: Unique identifier
- `username`: Login username
- `email`: Email address
- `password`: Hashed password
- `enabled`: Account status
- `roles`: User roles array
- `alias`: Display name
- `title`: Job title
- `avatar`: Avatar URL
- `language`: Preferred language
- `timezone`: User timezone
- `accountNumber`: Account identifier
- `internalRate`: Internal cost rate
- `systemAccount`: System account flag
- `auth`: Authentication type (ldap, saml, internal)

**Relationships**:
- OneToMany: Timesheets, UserPreferences, TeamMembers
- ManyToMany: Teams (through TeamMember)

### 2.6 Team Entity
**Purpose**: User groups with shared access

**Key Attributes**:
- `id`: Unique identifier
- `name`: Team name
- `color`: Display color

**Relationships**:
- OneToMany: TeamMembers
- ManyToMany: Users, Customers, Projects, Activities

### 2.7 Invoice Entity
**Purpose**: Generated invoices

**Key Attributes**:
- `id`: Unique identifier
- `customer`: Invoice customer
- `user`: Creator
- `invoiceNumber`: Invoice number
- `invoiceDate`: Invoice date
- `dueDate`: Payment due date
- `total`: Total amount
- `tax`: Tax amount
- `currency`: Invoice currency
- `status`: Invoice status
- `timezone`: Timezone for calculations

**Relationships**:
- ManyToOne: Customer, User
- OneToMany: InvoiceMeta


### 2.8 Rate Entities
**Purpose**: Define pricing rules at different levels

**Types**:
- **CustomerRate**: Customer-specific rates
- **ProjectRate**: Project-specific rates
- **ActivityRate**: Activity-specific rates

**Key Attributes**:
- `id`: Unique identifier
- `user`: User for whom rate applies (nullable)
- `rate`: Hourly rate amount
- `internalRate`: Internal cost rate
- `isFixed`: Whether rate is fixed
- `priority`: Rate priority for calculation

### 2.9 Supporting Entities

**Tag**: Categorization labels
- `id`, `name`, `color`

**WorkingTime**: User working hours configuration
- `user`, `date`, `expectedTime`, `actualTime`

**AccessToken**: API authentication tokens
- `user`, `token`, `name`, `expiresAt`

**Bookmark**: Quick access shortcuts
- `user`, `type`, `content`

---

## 3. REST API Endpoints

### 3.1 Timesheet API (`/api/timesheets`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/timesheets` | List timesheets with filters |
| GET | `/api/timesheets/{id}` | Get single timesheet |
| POST | `/api/timesheets` | Create new timesheet |
| PATCH | `/api/timesheets/{id}` | Update timesheet |
| DELETE | `/api/timesheets/{id}` | Delete timesheet |
| PATCH | `/api/timesheets/{id}/stop` | Stop running timesheet |
| PATCH | `/api/timesheets/{id}/restart` | Restart timesheet |
| POST | `/api/timesheets/{id}/duplicate` | Duplicate timesheet |
| PATCH | `/api/timesheets/{id}/meta` | Update metadata |
| GET | `/api/timesheets/active` | Get active timesheets |
| GET | `/api/timesheets/recent` | Get recent timesheets |

**Query Parameters**:
- `user`: Filter by user ID
- `customer`: Filter by customer ID
- `project`: Filter by project ID
- `activity`: Filter by activity ID
- `begin`: Start date filter
- `end`: End date filter
- `exported`: Filter by export status
- `active`: Filter active entries
- `billable`: Filter billable entries
- `tags`: Filter by tags
- `orderBy`: Sort field
- `order`: Sort direction (ASC/DESC)
- `page`: Page number
- `size`: Page size

### 3.2 Customer API (`/api/customers`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/customers` | List customers |
| GET | `/api/customers/{id}` | Get single customer |
| POST | `/api/customers` | Create customer |
| PATCH | `/api/customers/{id}` | Update customer |
| GET | `/api/customers/{id}/rates` | Get customer rates |
| POST | `/api/customers/{id}/rates` | Add customer rate |
| GET | `/api/customers/{id}/meta` | Get metadata |
| PATCH | `/api/customers/{id}/meta` | Update metadata |

### 3.3 Project API (`/api/projects`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/projects` | List projects |
| GET | `/api/projects/{id}` | Get single project |
| POST | `/api/projects` | Create project |
| PATCH | `/api/projects/{id}` | Update project |
| GET | `/api/projects/{id}/rates` | Get project rates |
| POST | `/api/projects/{id}/rates` | Add project rate |
| GET | `/api/projects/{id}/meta` | Get metadata |
| PATCH | `/api/projects/{id}/meta` | Update metadata |

**Query Parameters**:
- `customer`: Filter by customer ID
- `customers`: Filter by multiple customers
- `visible`: Filter by visibility
- `start`: Filter by start date
- `end`: Filter by end date
- `ignoreDates`: Ignore date filters
- `globalActivities`: Include global activities
- `orderBy`: Sort field
- `order`: Sort direction

### 3.4 Activity API (`/api/activities`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/activities` | List activities |
| GET | `/api/activities/{id}` | Get single activity |
| POST | `/api/activities` | Create activity |
| PATCH | `/api/activities/{id}` | Update activity |
| GET | `/api/activities/{id}/rates` | Get activity rates |
| POST | `/api/activities/{id}/rates` | Add activity rate |
| GET | `/api/activities/{id}/meta` | Get metadata |
| PATCH | `/api/activities/{id}/meta` | Update metadata |

**Query Parameters**:
- `project`: Filter by project ID
- `projects`: Filter by multiple projects
- `visible`: Filter by visibility
- `globals`: Include global activities
- `globalsFirst`: Sort globals first
- `orderBy`: Sort field
- `order`: Sort direction

### 3.5 User API (`/api/users`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users` | List users |
| GET | `/api/users/{id}` | Get single user |
| GET | `/api/users/me` | Get current user |
| POST | `/api/users` | Create user |
| PATCH | `/api/users/{id}` | Update user |

**Query Parameters**:
- `visible`: Filter by visibility
- `orderBy`: Sort field
- `order`: Sort direction
- `term`: Search term

### 3.6 Team API (`/api/teams`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/teams` | List teams |
| GET | `/api/teams/{id}` | Get single team |
| POST | `/api/teams` | Create team |
| PATCH | `/api/teams/{id}` | Update team |
| DELETE | `/api/teams/{id}` | Delete team |
| POST | `/api/teams/{id}/members/{userId}` | Add team member |
| DELETE | `/api/teams/{id}/members/{userId}` | Remove team member |
| POST | `/api/teams/{id}/customers/{customerId}` | Add customer access |
| DELETE | `/api/teams/{id}/customers/{customerId}` | Remove customer access |
| POST | `/api/teams/{id}/projects/{projectId}` | Add project access |
| DELETE | `/api/teams/{id}/projects/{projectId}` | Remove project access |
| POST | `/api/teams/{id}/activities/{activityId}` | Add activity access |
| DELETE | `/api/teams/{id}/activities/{activityId}` | Remove activity access |

### 3.7 Invoice API (`/api/invoices`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/invoices` | List invoices |
| GET | `/api/invoices/{id}` | Get single invoice |

### 3.8 Tag API (`/api/tags`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tags` | List tag names |
| GET | `/api/tags/find` | Search tags with details |
| POST | `/api/tags` | Create tag |
| DELETE | `/api/tags/{id}` | Delete tag |

### 3.9 Configuration API (`/api/config`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/config/timesheet` | Get timesheet configuration |
| GET | `/api/config/colors` | Get color configuration |

### 3.10 Status API (`/api`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/ping` | Health check |
| GET | `/api/version` | Get version info |
| GET | `/api/plugins` | List installed plugins |

### 3.11 Export API (`/api/export`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| DELETE | `/api/export/{id}` | Delete export template |

### 3.12 Actions API (`/api/actions`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/actions/timesheet/{id}/{view}/{locale}` | Get timesheet actions |
| GET | `/api/actions/activity/{id}/{view}/{locale}` | Get activity actions |
| GET | `/api/actions/project/{id}/{view}/{locale}` | Get project actions |
| GET | `/api/actions/customer/{id}/{view}/{locale}` | Get customer actions |


---

## 4. Business Workflows

### 4.1 Time Tracking Workflow

```
1. User Login
   ↓
2. Select Customer → Project → Activity
   ↓
3. Start Timer (POST /api/timesheets)
   - Creates timesheet with begin time
   - End time is NULL (running)
   ↓
4. Work on Task
   ↓
5. Stop Timer (PATCH /api/timesheets/{id}/stop)
   - Sets end time
   - Calculates duration
   - Applies rate calculation
   - Applies rounding rules
   ↓
6. Review & Edit (PATCH /api/timesheets/{id})
   - Update description
   - Adjust times
   - Add tags
   - Set billable status
   ↓
7. Export/Invoice
```

**Tracking Modes**:
- **Default Mode**: Manual start/end time entry
- **Duration Fixed Begin**: Enter duration with fixed start
- **Punch In/Out Mode**: Simple clock in/out

### 4.2 Rate Calculation Workflow

```
1. Timesheet Created/Updated
   ↓
2. Rate Calculator Triggered
   ↓
3. Priority-based Rate Selection:
   a. Activity Rate (highest priority)
   b. Project Rate
   c. Customer Rate
   d. User Default Rate
   ↓
4. Calculate Rates:
   - Hourly Rate
   - Internal Rate
   - Fixed Rate (if applicable)
   ↓
5. Apply to Timesheet
   ↓
6. Calculate Total:
   - Total = (Duration / 3600) * Hourly Rate
   - Or Fixed Rate if set
```

**Rate Calculation Modes**:
- **Classic**: Standard hourly calculation
- **Decimal**: Decimal-based calculation

### 4.3 Invoice Generation Workflow

```
1. Select Timesheets
   - Filter by customer, project, date range
   - Filter by exported status
   ↓
2. Preview Invoice
   - Calculate totals
   - Apply tax rules
   - Group by project/activity
   ↓
3. Generate Invoice (POST /api/invoices)
   - Create invoice record
   - Mark timesheets as exported
   - Generate invoice number
   ↓
4. Render Invoice
   - Apply invoice template
   - Generate PDF/HTML
   ↓
5. Send/Download Invoice
```

### 4.4 Project Budget Tracking Workflow

```
1. Set Project Budget
   - Financial budget (amount)
   - Time budget (hours)
   - Budget type (month/total)
   ↓
2. Track Time Against Project
   ↓
3. Calculate Budget Usage:
   - Sum timesheet durations
   - Sum timesheet rates
   ↓
4. Budget Alerts:
   - Warning at 80%
   - Alert at 100%
   ↓
5. Budget Reports
   - Current usage
   - Remaining budget
   - Projected completion
```

### 4.5 Team Access Control Workflow

```
1. Create Team
   ↓
2. Add Team Members
   - Assign users to team
   - Set team lead
   ↓
3. Grant Access:
   - Add customers to team
   - Add projects to team
   - Add activities to team
   ↓
4. Permission Enforcement:
   - Users see only team resources
   - Team leads have additional permissions
   ↓
5. Data Filtering:
   - Timesheets filtered by team access
   - Reports scoped to team data
```

### 4.6 User Authentication Workflow

```
1. Login Request
   ↓
2. Authentication Methods:
   a. Internal (Database)
      - Username/password validation
      - Password hashing (bcrypt)
   b. LDAP
      - LDAP server authentication
      - User sync
   c. SAML
      - SSO authentication
      - Attribute mapping
   ↓
3. Two-Factor Authentication (Optional)
   - TOTP verification
   - Backup codes
   ↓
4. Session Creation
   - Generate session token
   - Set user context
   ↓
5. API Token (Alternative)
   - Generate access token
   - Token-based authentication
```

### 4.7 Export Workflow

```
1. Select Export Template
   - PDF, Excel, CSV, HTML
   ↓
2. Configure Export:
   - Date range
   - Customers/Projects/Activities
   - Include/exclude fields
   ↓
3. Generate Export:
   - Query timesheets
   - Apply template
   - Format data
   ↓
4. Download/Email Export
   ↓
5. Mark as Exported (Optional)
   - Update timesheet export status
   - Prevent duplicate exports
```

### 4.8 Metadata Management Workflow

```
1. Define Custom Fields
   - Field name
   - Field type (text, number, date, choice)
   - Validation rules
   - Visibility settings
   ↓
2. Assign to Entity Type:
   - Customer metadata
   - Project metadata
   - Activity metadata
   - Timesheet metadata
   ↓
3. User Input:
   - Fill custom fields
   - Validate input
   ↓
4. Store Metadata:
   - Save to meta tables
   - Link to parent entity
   ↓
5. Use in Reports/Exports:
   - Include custom fields
   - Filter by metadata
```

---

## 5. Service Layer

### 5.1 Core Services

**TimesheetService**
- Create, update, delete timesheets
- Start/stop timers
- Calculate durations
- Apply rate calculations
- Validate timesheet rules

**ActivityService**
- Manage activities
- Activity statistics
- Budget tracking

**ProjectService**
- Manage projects
- Project statistics
- Budget tracking

**CustomerService**
- Manage customers
- Customer statistics

**UserService**
- User management
- Authentication
- Profile management

**TeamService**
- Team management
- Member management
- Access control

**InvoiceService**
- Invoice generation
- Template rendering
- Export marking

**RateService**
- Rate calculation
- Rate priority resolution
- Rate history

### 5.2 Calculation Services

**RateCalculator**
- Calculate hourly rates
- Calculate internal rates
- Apply fixed rates

**DurationCalculator**
- Calculate timesheet duration
- Apply rounding rules

**BillableCalculator**
- Determine billable status
- Apply billable rules

**RoundingService**
- Floor rounding
- Ceiling rounding
- Closest rounding
- Custom rounding rules

### 5.3 Tracking Services

**TrackingModeService**
- Manage tracking modes
- Mode-specific validation

**WorkingTimeService**
- Track working hours
- Calculate expected vs actual time

### 5.4 Configuration Services

**ConfigurationService**
- System configuration
- Feature flags
- Default values

**LocaleService**
- Language management
- Timezone handling
- Currency formatting

### 5.5 Security Services

**RoleService**
- Role management
- Permission assignment

**RolePermissionManager**
- Permission checking
- Access control

**AclDecisionManager**
- Authorization decisions
- Resource access control

### 5.6 Reporting Services

**ReportingService**
- Generate reports
- Statistical analysis
- Data aggregation

**ExportService**
- Export data
- Template rendering
- Format conversion

### 5.7 Integration Services

**LdapManager**
- LDAP authentication
- User synchronization

**SamlService**
- SAML authentication
- SSO integration

**PluginManager**
- Plugin loading
- Plugin lifecycle

**PackageManager**
- Plugin installation
- Dependency management


---

## 6. Data Model Relationships

### 6.1 Entity Relationship Diagram (Textual)

```
Customer (1) ──────< (N) Project
    │                      │
    │                      │
    │                      └──< (N) Activity
    │                              │
    │                              │
    └──────────────────────────────┴──< (N) Timesheet >──── (N) User
                                           │
                                           │
                                           └──< (N) TimesheetMeta
                                           └──< (N) Tag (M:N)

User (1) ──────< (N) TeamMember >──── (N) Team
                                          │
                                          ├──< (N) Customer (M:N)
                                          ├──< (N) Project (M:N)
                                          └──< (N) Activity (M:N)

Customer (1) ──────< (N) CustomerRate
Project (1) ──────< (N) ProjectRate
Activity (1) ──────< (N) ActivityRate

Customer (1) ──────< (N) Invoice >──── (N) User
```

### 6.2 Key Relationships

**Hierarchical Relationships**:
```
Customer
  └── Project
       └── Activity
            └── Timesheet
```

**User Relationships**:
```
User
  ├── Timesheet (creator)
  ├── TeamMember (membership)
  ├── UserPreference (settings)
  ├── Invoice (creator)
  └── AccessToken (API access)
```

**Team Relationships**:
```
Team
  ├── TeamMember (users)
  ├── Customer (access)
  ├── Project (access)
  └── Activity (access)
```

**Rate Relationships**:
```
Rate (abstract)
  ├── CustomerRate → Customer
  ├── ProjectRate → Project
  └── ActivityRate → Activity
```

**Metadata Relationships**:
```
MetaTableTypeInterface (interface)
  ├── CustomerMeta → Customer
  ├── ProjectMeta → Project
  ├── ActivityMeta → Activity
  ├── TimesheetMeta → Timesheet
  ├── InvoiceMeta → Invoice
  └── InvoiceTemplateMeta → InvoiceTemplate
```

### 6.3 Database Tables

**Core Tables**:
- `kimai2_users` - User accounts
- `kimai2_customers` - Customers
- `kimai2_projects` - Projects
- `kimai2_activities` - Activities
- `kimai2_timesheet` - Time entries

**Relationship Tables**:
- `kimai2_teams` - Teams
- `kimai2_teams_users` - Team membership
- `kimai2_teams_customers` - Team customer access
- `kimai2_teams_projects` - Team project access
- `kimai2_teams_activities` - Team activity access

**Rate Tables**:
- `kimai2_customers_rates` - Customer rates
- `kimai2_projects_rates` - Project rates
- `kimai2_activities_rates` - Activity rates

**Metadata Tables**:
- `kimai2_customers_meta` - Customer metadata
- `kimai2_projects_meta` - Project metadata
- `kimai2_activities_meta` - Activity metadata
- `kimai2_timesheet_meta` - Timesheet metadata
- `kimai2_invoices_meta` - Invoice metadata

**Configuration Tables**:
- `kimai2_configuration` - System configuration
- `kimai2_user_preferences` - User preferences
- `kimai2_roles` - User roles
- `kimai2_roles_permissions` - Role permissions

**Financial Tables**:
- `kimai2_invoices` - Invoices
- `kimai2_invoice_templates` - Invoice templates
- `kimai2_taxes` - Tax configurations

**Supporting Tables**:
- `kimai2_tags` - Tags
- `kimai2_timesheet_tags` - Timesheet tag associations
- `kimai2_bookmarks` - User bookmarks
- `kimai2_access_tokens` - API tokens
- `kimai2_working_times` - Working time records
- `kimai2_export_templates` - Export templates

---

## 7. Complete Entity List

### 7.1 Primary Entities
1. **AccessToken** - API authentication tokens
2. **Activity** - Trackable activities/tasks
3. **ActivityMeta** - Activity custom fields
4. **ActivityRate** - Activity-specific rates
5. **Bookmark** - User quick access bookmarks
6. **Customer** - Clients/organizations
7. **CustomerComment** - Customer comments
8. **CustomerMeta** - Customer custom fields
9. **CustomerRate** - Customer-specific rates
10. **ExportTemplate** - Data export templates
11. **Invoice** - Generated invoices
12. **InvoiceMeta** - Invoice custom fields
13. **InvoiceTemplate** - Invoice generation templates
14. **InvoiceTemplateMeta** - Invoice template custom fields
15. **Project** - Projects
16. **ProjectComment** - Project comments
17. **ProjectMeta** - Project custom fields
18. **ProjectRate** - Project-specific rates
19. **Role** - User roles
20. **RolePermission** - Role permissions
21. **Tag** - Categorization tags
22. **Tax** - Tax configurations
23. **Team** - User teams
24. **TeamMember** - Team membership
25. **Timesheet** - Time tracking entries
26. **TimesheetMeta** - Timesheet custom fields
27. **User** - System users
28. **UserPreference** - User preferences
29. **WorkingTime** - Working hours tracking

### 7.2 Interfaces & Traits
- **CommentInterface** - Comment entities
- **EntityWithBudget** - Entities with budget tracking
- **EntityWithMetaFields** - Entities with custom fields
- **ExportableItem** - Exportable entities
- **MetaTableTypeInterface** - Metadata fields
- **RateInterface** - Rate entities
- **BudgetTrait** - Budget functionality
- **ColorTrait** - Color property
- **CommentTableTypeTrait** - Comment functionality
- **MetaTableTypeTrait** - Metadata functionality
- **ModifiedTrait** - Modification tracking
- **CreatedTrait** - Creation tracking

---

## 8. Technology Stack

### 8.1 Backend
- **Framework**: Symfony 6.x
- **ORM**: Doctrine ORM 2.x
- **Database**: MariaDB 10.6+ / MySQL 8.4+
- **PHP**: 8.1+ (supports 8.2, 8.3, 8.4, 8.5)
- **API**: REST with FOSRestBundle
- **Serialization**: JMS Serializer
- **Authentication**: Symfony Security, LDAP, SAML
- **2FA**: TOTP (scheb/2fa-bundle)

### 8.2 Frontend
- **Framework**: Tabler (Bootstrap 5)
- **JavaScript**: Vanilla JS with modules
- **Build Tool**: Webpack Encore
- **Charts**: Chart.js
- **Calendar**: FullCalendar
- **Date Picker**: Litepicker
- **Select**: Tom Select

### 8.3 Additional Libraries
- **PDF Generation**: mPDF
- **Excel Export**: PhpSpreadsheet
- **CSV**: League CSV
- **QR Codes**: endroid/qr-code
- **Markdown**: Parsedown
- **ZUGFeRD**: E-invoicing support

---

## 9. Key Design Patterns

### 9.1 Repository Pattern
- All entities have dedicated repositories
- Query logic encapsulated in repositories
- Custom query methods for complex queries

### 9.2 Service Layer Pattern
- Business logic in service classes
- Controllers delegate to services
- Services are reusable across contexts

### 9.3 Strategy Pattern
- **Tracking Modes**: Different time tracking strategies
- **Rate Calculators**: Different rate calculation strategies
- **Rounding**: Different rounding strategies
- **Export Renderers**: Different export format strategies

### 9.4 Factory Pattern
- **RateCalculatorFactory**: Creates rate calculators
- **TrackingModeFactory**: Creates tracking modes
- **ExportRendererFactory**: Creates export renderers

### 9.5 Observer Pattern
- **Doctrine Events**: Entity lifecycle events
- **Symfony Events**: Application events
- **Event Subscribers**: React to domain events

### 9.6 Decorator Pattern
- **Rate Calculators**: Chain of rate calculations
- **Timesheet Calculators**: Chain of calculations

---

## 10. Security Model

### 10.1 Authentication
- **Internal**: Database-backed authentication
- **LDAP**: LDAP server authentication
- **SAML**: Single Sign-On
- **API Tokens**: Token-based API access
- **2FA**: TOTP two-factor authentication

### 10.2 Authorization
- **Role-Based**: ROLE_USER, ROLE_TEAMLEAD, ROLE_ADMIN, ROLE_SUPER_ADMIN
- **Permission-Based**: Granular permissions per resource
- **Team-Based**: Access scoped to team resources
- **Voter System**: Symfony voters for complex authorization

### 10.3 Permissions
- `view_*`: View resources
- `edit_*`: Edit resources
- `create_*`: Create resources
- `delete_*`: Delete resources
- `view_all_data`: See all data (admin)
- `view_team_data`: See team data
- `view_own_data`: See own data only

---

## Document Version
- **Version**: 1.0
- **Date**: 2026-03-16
- **Kimai Version**: 2.51.0

