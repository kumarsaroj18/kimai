# Kimai Migration Plan: PHP/Symfony to Java/Spring Boot + React

**Document Version**: 1.0  
**Date**: 2026-03-17  
**Status**: DRAFT - Awaiting Clarifications  
**Estimated Effort**: 6-12 months (based on scope)

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Current System Analysis](#2-current-system-analysis)
3. [Target Architecture](#3-target-architecture)
4. [Migration Strategy](#4-migration-strategy)
5. [Detailed Migration Plan](#5-detailed-migration-plan)
6. [Technology Mapping](#6-technology-mapping)
7. [Data Migration Strategy](#7-data-migration-strategy)
8. [Risk Assessment](#8-risk-assessment)
9. [Timeline & Milestones](#9-timeline--milestones)
10. [Resource Requirements](#10-resource-requirements)
11. [Testing Strategy](#11-testing-strategy)
12. [Deployment Strategy](#12-deployment-strategy)

---

## 1. Executive Summary

### 1.1 Migration Overview

**Current Stack**:
- Backend: PHP 8.1-8.5 + Symfony 6.4
- Frontend: Twig templates + Vanilla JavaScript
- Database: MariaDB/MySQL
- Total: ~1,024 PHP files

**Target Stack**:
- Backend: Java 17 + Spring Boot 3.x
- Frontend: React 18+ with TypeScript
- Database: MariaDB/MySQL (or PostgreSQL)
- Architecture: RESTful API + SPA

### 1.2 Migration Drivers

**Why Migrate?**
- ✅ Better performance and scalability with Java
- ✅ Stronger type safety with Java + TypeScript
- ✅ Modern frontend with React ecosystem
- ✅ Better IDE support and tooling
- ✅ Larger enterprise adoption
- ✅ Better mobile app integration path

**Challenges**:
- ⚠️ Complete rewrite required (no direct migration path)
- ⚠️ Learning curve for team
- ⚠️ Data migration complexity
- ⚠️ Feature parity maintenance
- ⚠️ Integration compatibility

### 1.3 Key Decisions Required

**CRITICAL - Please provide answers**:

1. **Migration Approach**: 
   - [ ] Big Bang (complete rewrite, then switch)
   - [ ] Strangler Pattern (gradual migration)
   - [ ] Parallel Run (both systems simultaneously)

2. **Architecture Style**:
   - [ ] Monolithic Spring Boot
   - [ ] Microservices
   - [ ] Modular Monolith

3. **API Compatibility**:
   - [ ] Maintain backward compatibility
   - [ ] New API design (breaking changes)

4. **Database**:
   - [ ] Keep existing schema
   - [ ] Redesign schema
   - [ ] Switch to PostgreSQL

5. **Timeline**:
   - [ ] 3-6 months (MVP)
   - [ ] 6-12 months (full feature parity)
   - [ ] 12+ months (phased approach)

---

## 2. Current System Analysis

### 2.1 Codebase Statistics

**Backend (PHP/Symfony)**:
```
Total PHP Files: 1,024
├── Controllers: ~50 files
├── Entities: 42 files
├── Repositories: 31 files
├── Services: ~100 files
├── Forms: ~50 files
├── API Controllers: 15 files
├── Event Subscribers: ~20 files
├── Commands: 26 files
└── Other: ~690 files
```

**Frontend**:
```
├── Twig Templates: ~200 files
├── JavaScript: ~50 files
├── SCSS: ~30 files
└── Assets: Various
```

**Database**:
```
├── Tables: 40+ tables
├── Migrations: 74 migration files
├── Indexes: 50+ indexes
└── Relationships: Complex hierarchy
```

### 2.2 Core Modules Analysis

#### 2.2.1 Time Tracking Module
**Complexity**: HIGH  
**Files**: ~150  
**Key Components**:
- Timesheet CRUD operations
- Multiple tracking modes (Default, Duration, Punch In/Out)
- Rate calculation engine
- Duration calculation
- Rounding logic
- Billable calculation
- Export functionality

**Migration Effort**: 8-10 weeks

#### 2.2.2 Project Management Module
**Complexity**: MEDIUM  
**Files**: ~80  
**Key Components**:
- Customer/Project/Activity hierarchy
- Budget tracking
- Metadata management
- Rate configuration
- Comments system

**Migration Effort**: 4-6 weeks

#### 2.2.3 User & Team Management
**Complexity**: MEDIUM  
**Files**: ~60  
**Key Components**:
- User authentication (Internal, LDAP, SAML)
- Two-factor authentication
- Role-based access control
- Team-based permissions
- User preferences

**Migration Effort**: 4-6 weeks

#### 2.2.4 Financial Module
**Complexity**: HIGH  
**Files**: ~70  
**Key Components**:
- Invoice generation
- Template rendering
- PDF generation
- Tax calculation
- Multi-currency support
- Export marking

**Migration Effort**: 6-8 weeks

#### 2.2.5 Reporting Module
**Complexity**: MEDIUM  
**Files**: ~50  
**Key Components**:
- 15+ report types
- Data aggregation
- Chart generation
- Export formats (PDF, Excel, CSV)

**Migration Effort**: 4-6 weeks

#### 2.2.6 API Module
**Complexity**: MEDIUM  
**Files**: ~20  
**Key Components**:
- 12 REST API controllers
- 80+ endpoints
- Serialization
- API documentation (OpenAPI)

**Migration Effort**: 4-6 weeks

#### 2.2.7 Configuration & Settings
**Complexity**: LOW  
**Files**: ~30  
**Key Components**:
- System configuration
- User preferences
- Locale management
- Feature flags

**Migration Effort**: 2-3 weeks

#### 2.2.8 Plugin System
**Complexity**: HIGH  
**Files**: ~40  
**Key Components**:
- Plugin discovery
- Plugin lifecycle
- Event system
- Service injection

**Migration Effort**: 6-8 weeks (or skip if not needed)

### 2.3 External Dependencies

**Authentication**:
- LDAP integration
- SAML SSO
- 2FA (TOTP)

**Document Generation**:
- PDF (mPDF)
- Excel (PhpSpreadsheet)
- CSV (League CSV)
- Word (PhpWord)

**Other**:
- Email (Symfony Mailer)
- QR Code generation
- Markdown parsing
- ZUGFeRD (e-invoicing)

### 2.4 Database Schema Analysis

**Core Tables** (must migrate):
```
kimai2_users (42 columns)
kimai2_customers (20 columns)
kimai2_projects (18 columns)
kimai2_activities (14 columns)
kimai2_timesheet (25 columns)
kimai2_invoices (15 columns)
kimai2_teams (5 columns)
kimai2_roles (5 columns)
kimai2_configuration (5 columns)
```

**Relationship Tables**:
```
kimai2_teams_users
kimai2_teams_customers
kimai2_teams_projects
kimai2_teams_activities
kimai2_timesheet_tags
```

**Metadata Tables**:
```
kimai2_customers_meta
kimai2_projects_meta
kimai2_activities_meta
kimai2_timesheet_meta
kimai2_invoices_meta
```

**Rate Tables**:
```
kimai2_customers_rates
kimai2_projects_rates
kimai2_activities_rates
```

**Total Estimated Records** (production):
- Users: 100-10,000
- Customers: 50-5,000
- Projects: 100-10,000
- Activities: 200-20,000
- Timesheets: 10,000-1,000,000+
- Invoices: 100-10,000

---

## 3. Target Architecture

### 3.1 Proposed Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend (SPA)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │Dashboard │  │Timesheet │  │Projects  │  │ Reports  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ REST API (JSON)
                         │ HTTPS
┌────────────────────────▼────────────────────────────────────┐
│              Spring Boot Backend (Java 17)                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              REST Controllers Layer                   │  │
│  │  @RestController + @RequestMapping                    │  │
│  └────────────────────┬─────────────────────────────────┘  │
│  ┌────────────────────▼─────────────────────────────────┐  │
│  │              Service Layer                            │  │
│  │  @Service + Business Logic                            │  │
│  └────────────────────┬─────────────────────────────────┘  │
│  ┌────────────────────▼─────────────────────────────────┐  │
│  │              Repository Layer                         │  │
│  │  Spring Data JPA + Custom Queries                     │  │
│  └────────────────────┬─────────────────────────────────┘  │
└────────────────────────┼─────────────────────────────────────┘
                         │
┌────────────────────────▼─────────────────────────────────────┐
│                  MariaDB/MySQL Database                       │
│              (Existing schema or redesigned)                  │
└───────────────────────────────────────────────────────────────┘
```

### 3.2 Technology Stack Mapping

#### Backend Stack

**Core Framework**:
```
Symfony 6.4          →  Spring Boot 3.2+
PHP 8.1-8.5          →  Java 17 (LTS)
Doctrine ORM         →  Spring Data JPA + Hibernate
Symfony Security     →  Spring Security
Symfony Validator    →  Jakarta Bean Validation
```

**API & Serialization**:
```
FOSRestBundle        →  Spring Web MVC
JMS Serializer       →  Jackson
OpenAPI (Nelmio)     →  SpringDoc OpenAPI
```

**Authentication**:
```
Symfony Security     →  Spring Security
LDAP Bundle          →  Spring LDAP
SAML (OneLogin)      →  Spring Security SAML
2FA (scheb)          →  Spring Security + Google Authenticator
```

**Database**:
```
Doctrine Migrations  →  Flyway or Liquibase
Doctrine Query       →  JPQL or Criteria API
```

**Document Generation**:
```
mPDF                 →  iText or Apache PDFBox
PhpSpreadsheet       →  Apache POI
League CSV           →  OpenCSV or Apache Commons CSV
```

**Utilities**:
```
Symfony Mailer       →  Spring Mail (JavaMail)
Monolog              →  SLF4J + Logback
Symfony Cache        →  Spring Cache + Redis/Caffeine
```

#### Frontend Stack

**Core Framework**:
```
Twig Templates       →  React 18+ Components
Vanilla JavaScript   →  TypeScript
Webpack Encore       →  Vite or Create React App
```

**UI Framework**:
```
Tabler (Bootstrap 5) →  Material-UI or Ant Design or Tailwind CSS
FontAwesome          →  React Icons or Material Icons
```

**State Management**:
```
Server-side state    →  Redux Toolkit or Zustand or React Query
```

**Data Fetching**:
```
Fetch API            →  Axios or React Query
```

**Charts & Visualization**:
```
Chart.js             →  Recharts or Chart.js (React wrapper)
FullCalendar         →  React Big Calendar or FullCalendar React
```

**Form Handling**:
```
Symfony Forms        →  React Hook Form or Formik
```

**Date/Time**:
```
Litepicker           →  date-fns or Day.js with React DatePicker
```

**Build & Dev Tools**:
```
Webpack              →  Vite
Babel                →  esbuild (via Vite)
ESLint               →  ESLint + TypeScript ESLint
```

### 3.3 Project Structure

#### Backend (Spring Boot)

```
kimai-backend/
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── com/kimai/
│   │   │       ├── KimaiApplication.java
│   │   │       ├── config/
│   │   │       │   ├── SecurityConfig.java
│   │   │       │   ├── JpaConfig.java
│   │   │       │   └── OpenApiConfig.java
│   │   │       ├── controller/
│   │   │       │   ├── TimesheetController.java
│   │   │       │   ├── ProjectController.java
│   │   │       │   └── ...
│   │   │       ├── service/
│   │   │       │   ├── TimesheetService.java
│   │   │       │   ├── RateCalculationService.java
│   │   │       │   └── ...
│   │   │       ├── repository/
│   │   │       │   ├── TimesheetRepository.java
│   │   │       │   └── ...
│   │   │       ├── entity/
│   │   │       │   ├── Timesheet.java
│   │   │       │   ├── User.java
│   │   │       │   └── ...
│   │   │       ├── dto/
│   │   │       │   ├── TimesheetDTO.java
│   │   │       │   └── ...
│   │   │       ├── mapper/
│   │   │       │   └── TimesheetMapper.java
│   │   │       ├── security/
│   │   │       │   ├── JwtTokenProvider.java
│   │   │       │   └── ...
│   │   │       ├── exception/
│   │   │       │   └── GlobalExceptionHandler.java
│   │   │       └── util/
│   │   │           └── ...
│   │   └── resources/
│   │       ├── application.yml
│   │       ├── application-dev.yml
│   │       ├── application-prod.yml
│   │       └── db/migration/
│   │           └── V1__initial_schema.sql
│   └── test/
│       └── java/
│           └── com/kimai/
│               ├── controller/
│               ├── service/
│               └── repository/
├── pom.xml (or build.gradle)
└── README.md
```

#### Frontend (React)

```
kimai-frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── App.tsx
│   ├── index.tsx
│   ├── components/
│   │   ├── common/
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   └── ...
│   │   ├── timesheet/
│   │   │   ├── TimesheetList.tsx
│   │   │   ├── TimesheetForm.tsx
│   │   │   └── TimesheetTimer.tsx
│   │   ├── project/
│   │   │   └── ...
│   │   └── layout/
│   │       ├── Header.tsx
│   │       ├── Sidebar.tsx
│   │       └── Footer.tsx
│   ├── pages/
│   │   ├── Dashboard.tsx
│   │   ├── Timesheet.tsx
│   │   ├── Projects.tsx
│   │   └── ...
│   ├── services/
│   │   ├── api.ts
│   │   ├── timesheetService.ts
│   │   └── ...
│   ├── store/
│   │   ├── store.ts
│   │   ├── slices/
│   │   │   ├── authSlice.ts
│   │   │   ├── timesheetSlice.ts
│   │   │   └── ...
│   │   └── hooks.ts
│   ├── types/
│   │   ├── timesheet.ts
│   │   ├── user.ts
│   │   └── ...
│   ├── utils/
│   │   ├── dateUtils.ts
│   │   ├── formatters.ts
│   │   └── ...
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   ├── useTimesheet.ts
│   │   └── ...
│   └── styles/
│       └── ...
├── package.json
├── tsconfig.json
├── vite.config.ts
└── README.md
```


---

## 4. Migration Strategy

### 4.1 Chosen Approach: Big Bang Migration

**Strategy**: Complete rewrite with parallel development, then cutover

**Rationale**:
- Clean slate with modern architecture
- No legacy code constraints
- Faster development without compatibility layers
- Clear separation between old and new systems

**Approach**:
```
Phase 1: Setup & Foundation (Weeks 1-4)
Phase 2: Core Development (Weeks 5-16)
Phase 3: Integration & Testing (Weeks 17-20)
Phase 4: Data Migration & Cutover (Weeks 21-24)
```

### 4.2 Architecture Decision: Modular Monolith

**Structure**:
```
kimai-backend/
├── kimai-core/           # Shared entities, DTOs
├── kimai-timesheet/      # Time tracking module
├── kimai-project/        # Project management module
├── kimai-user/           # User & auth module
├── kimai-financial/      # Invoice & billing module
├── kimai-reporting/      # Reports & analytics module
└── kimai-api/            # REST API layer
```

**Benefits**:
- ✅ Clear module boundaries
- ✅ Independent development
- ✅ Easy to extract to microservices later
- ✅ Simpler deployment than microservices
- ✅ Better performance than distributed system

### 4.3 API Design: New RESTful API

**Design Principles**:
- RESTful conventions
- JSON:API specification
- Consistent error handling
- Pagination with cursor-based approach
- Filtering with query parameters
- Versioning via URL path (/api/v1/)

**Breaking Changes from PHP API**:
- New endpoint structure
- Different response format
- JWT authentication (vs session/token)
- GraphQL endpoint for complex queries (optional)

### 4.4 Database: PostgreSQL Migration

**Migration Path**:
```
MariaDB/MySQL → PostgreSQL 16
```

**Reasons for PostgreSQL**:
- ✅ Better JSON support
- ✅ Advanced indexing (GiST, GIN)
- ✅ Full-text search
- ✅ Better concurrency
- ✅ JSONB for metadata
- ✅ Better Spring Boot integration

**Schema Changes**:
- Rename tables (remove kimai2_ prefix)
- Use JSONB for metadata instead of separate tables
- Add proper constraints and indexes
- Use PostgreSQL-specific features (arrays, JSONB)

---

## 5. Detailed Migration Plan

### 5.1 Phase 1: Foundation & Setup (Weeks 1-4)

#### Week 1: Project Setup & Infrastructure

**Backend Setup**:
- [ ] Create Spring Boot 3.2 project with Maven
- [ ] Setup multi-module structure
- [ ] Configure PostgreSQL connection
- [ ] Setup Flyway for migrations
- [ ] Configure Spring Security
- [ ] Setup logging (SLF4J + Logback)
- [ ] Configure application.yml (dev, prod profiles)

**Frontend Setup**:
- [ ] Create React 18 + TypeScript project with Vite
- [ ] Setup Material-UI theme
- [ ] Configure Redux Toolkit
- [ ] Setup React Router
- [ ] Configure Axios for API calls
- [ ] Setup ESLint + Prettier
- [ ] Configure environment variables

**DevOps Setup**:
- [ ] Setup Git repository structure
- [ ] Configure Docker Compose for local dev
- [ ] Setup CI/CD pipeline (GitHub Actions/Jenkins)
- [ ] Configure SonarQube for code quality
- [ ] Setup test coverage reporting

**Deliverables**:
- ✅ Running Spring Boot application
- ✅ Running React application
- ✅ PostgreSQL database connection
- ✅ CI/CD pipeline configured

#### Week 2: Core Domain Models

**Backend Tasks**:
- [ ] Create core entities (User, Customer, Project, Activity, Timesheet)
- [ ] Setup JPA relationships
- [ ] Create base repository interfaces
- [ ] Implement audit fields (createdAt, updatedAt)
- [ ] Create DTOs for all entities
- [ ] Setup MapStruct for entity-DTO mapping
- [ ] Write unit tests for entities

**Database Tasks**:
- [ ] Design PostgreSQL schema
- [ ] Create Flyway migration scripts
- [ ] Setup indexes
- [ ] Create database constraints
- [ ] Setup test data fixtures

**Frontend Tasks**:
- [ ] Define TypeScript interfaces for all entities
- [ ] Create Redux slices for core entities
- [ ] Setup API service layer
- [ ] Create common components (Button, Input, Table, etc.)

**Deliverables**:
- ✅ All core entities created
- ✅ Database schema migrated
- ✅ TypeScript types defined
- ✅ 80%+ test coverage

#### Week 3: Authentication & Authorization

**Backend Tasks**:
- [ ] Implement JWT authentication
- [ ] Create UserDetailsService
- [ ] Setup Spring Security configuration
- [ ] Implement role-based access control
- [ ] Create authentication endpoints (login, logout, refresh)
- [ ] Implement password encryption (BCrypt)
- [ ] Add 2FA support (TOTP)
- [ ] Write security tests

**Frontend Tasks**:
- [ ] Create login page
- [ ] Implement authentication flow
- [ ] Setup protected routes
- [ ] Create auth context/hooks
- [ ] Implement token refresh logic
- [ ] Add 2FA UI
- [ ] Create user profile page

**Deliverables**:
- ✅ Working authentication system
- ✅ JWT token management
- ✅ Protected routes
- ✅ 2FA implementation

#### Week 4: API Foundation & Documentation

**Backend Tasks**:
- [ ] Setup SpringDoc OpenAPI
- [ ] Create base controller classes
- [ ] Implement global exception handler
- [ ] Setup request/response logging
- [ ] Create pagination utilities
- [ ] Implement filtering framework
- [ ] Add API versioning
- [ ] Write API documentation

**Frontend Tasks**:
- [ ] Create API client with Axios
- [ ] Implement request/response interceptors
- [ ] Setup error handling
- [ ] Create loading states
- [ ] Implement toast notifications
- [ ] Create layout components (Header, Sidebar, Footer)

**Deliverables**:
- ✅ API documentation (Swagger UI)
- ✅ Error handling framework
- ✅ Pagination & filtering
- ✅ Base UI layout

---

### 5.2 Phase 2: Core Feature Development (Weeks 5-16)

#### Weeks 5-7: Time Tracking Module (HIGH PRIORITY)

**Backend Tasks**:
- [ ] Create TimesheetController with CRUD endpoints
- [ ] Implement TimesheetService with business logic
- [ ] Create tracking mode strategies (Default, Duration, Punch In/Out)
- [ ] Implement duration calculator
- [ ] Create rounding service (Floor, Ceil, Closest)
- [ ] Implement billable calculator
- [ ] Add timesheet validation rules
- [ ] Create timer start/stop endpoints
- [ ] Implement recent timesheets query
- [ ] Add active timesheets endpoint
- [ ] Write comprehensive tests

**Frontend Tasks**:
- [ ] Create Timesheet list page with filtering
- [ ] Implement Timesheet form (create/edit)
- [ ] Create timer component (start/stop/pause)
- [ ] Add duration display and editing
- [ ] Implement quick entry form
- [ ] Create calendar view for timesheets
- [ ] Add bulk operations (delete, export)
- [ ] Implement real-time timer updates
- [ ] Add keyboard shortcuts
- [ ] Create mobile-responsive design

**Database Tasks**:
- [ ] Optimize timesheet queries
- [ ] Add indexes for common filters
- [ ] Create materialized views for statistics

**Deliverables**:
- ✅ Full timesheet CRUD
- ✅ Working timer functionality
- ✅ Multiple tracking modes
- ✅ Calendar view
- ✅ 85%+ test coverage

#### Weeks 8-10: Project Management Module

**Backend Tasks**:
- [ ] Create CustomerController with CRUD
- [ ] Create ProjectController with CRUD
- [ ] Create ActivityController with CRUD
- [ ] Implement hierarchical queries (Customer → Project → Activity)
- [ ] Add budget tracking logic
- [ ] Implement metadata management (JSONB)
- [ ] Create rate configuration endpoints
- [ ] Add visibility/status management
- [ ] Implement search and filtering
- [ ] Write tests

**Frontend Tasks**:
- [ ] Create Customer list and form
- [ ] Create Project list and form
- [ ] Create Activity list and form
- [ ] Implement hierarchical selection (cascading dropdowns)
- [ ] Add budget tracking UI
- [ ] Create metadata editor
- [ ] Implement rate configuration UI
- [ ] Add color picker for entities
- [ ] Create project dashboard
- [ ] Add quick create modals

**Deliverables**:
- ✅ Customer/Project/Activity CRUD
- ✅ Hierarchical management
- ✅ Budget tracking
- ✅ Metadata support

#### Weeks 11-12: Rate Calculation Engine

**Backend Tasks**:
- [ ] Create RateCalculationService
- [ ] Implement rate priority resolver
- [ ] Create rate strategies (Classic, Decimal)
- [ ] Implement CustomerRate, ProjectRate, ActivityRate
- [ ] Add user-specific rate overrides
- [ ] Create rate history tracking
- [ ] Implement fixed rate vs hourly rate logic
- [ ] Add internal rate calculation
- [ ] Write calculation tests with edge cases

**Frontend Tasks**:
- [ ] Create rate configuration UI
- [ ] Add rate priority visualization
- [ ] Implement rate calculator preview
- [ ] Create rate history view
- [ ] Add rate testing tool

**Deliverables**:
- ✅ Complete rate calculation engine
- ✅ Rate configuration UI
- ✅ 90%+ test coverage for calculations

#### Weeks 13-14: User & Team Management

**Backend Tasks**:
- [ ] Create UserController with CRUD
- [ ] Create TeamController with CRUD
- [ ] Implement team membership management
- [ ] Add team-based access control
- [ ] Create permission resolver
- [ ] Implement user preferences
- [ ] Add LDAP integration (Spring LDAP)
- [ ] Add SAML integration (Spring Security SAML)
- [ ] Implement user search and filtering
- [ ] Write security tests

**Frontend Tasks**:
- [ ] Create User list and form
- [ ] Create Team list and form
- [ ] Implement team member management
- [ ] Add permission matrix UI
- [ ] Create user preferences page
- [ ] Implement avatar upload
- [ ] Add user activity log
- [ ] Create team dashboard

**Deliverables**:
- ✅ User management
- ✅ Team management
- ✅ LDAP/SAML integration
- ✅ Permission system

#### Weeks 15-16: Financial Module (Invoicing)

**Backend Tasks**:
- [ ] Create InvoiceController
- [ ] Implement invoice generation service
- [ ] Create invoice template engine
- [ ] Add PDF generation (iText or Apache PDFBox)
- [ ] Implement tax calculation
- [ ] Add multi-currency support
- [ ] Create invoice numbering service
- [ ] Implement export marking
- [ ] Add invoice status workflow
- [ ] Write invoice tests

**Frontend Tasks**:
- [ ] Create Invoice list page
- [ ] Implement invoice preview
- [ ] Create invoice template editor
- [ ] Add invoice generation wizard
- [ ] Implement PDF viewer
- [ ] Create invoice status management
- [ ] Add payment tracking
- [ ] Implement invoice email sending

**Deliverables**:
- ✅ Invoice generation
- ✅ PDF export
- ✅ Template system
- ✅ Tax calculation

---

### 5.3 Phase 3: Advanced Features & Integration (Weeks 17-20)

#### Week 17: Reporting Module

**Backend Tasks**:
- [ ] Create ReportController
- [ ] Implement report query builders
- [ ] Create data aggregation services
- [ ] Add export services (PDF, Excel, CSV)
- [ ] Implement Apache POI for Excel
- [ ] Create chart data endpoints
- [ ] Add scheduled reports
- [ ] Write report tests

**Frontend Tasks**:
- [ ] Create report dashboard
- [ ] Implement report filters
- [ ] Add chart components (Recharts)
- [ ] Create report templates
- [ ] Implement export functionality
- [ ] Add report scheduling UI
- [ ] Create custom report builder

**Deliverables**:
- ✅ 10+ report types
- ✅ Export functionality
- ✅ Chart visualizations

#### Week 18: Export & Import

**Backend Tasks**:
- [ ] Create ExportController
- [ ] Implement CSV export (OpenCSV)
- [ ] Implement Excel export (Apache POI)
- [ ] Add data import service
- [ ] Create import validation
- [ ] Implement bulk operations
- [ ] Add export templates
- [ ] Write import/export tests

**Frontend Tasks**:
- [ ] Create export wizard
- [ ] Implement import UI
- [ ] Add file upload component
- [ ] Create import preview
- [ ] Add validation feedback
- [ ] Implement progress tracking

**Deliverables**:
- ✅ Multi-format export
- ✅ Data import
- ✅ Validation

#### Week 19: Notifications & Email

**Backend Tasks**:
- [ ] Setup Spring Mail
- [ ] Create email template engine
- [ ] Implement notification service
- [ ] Add email queue
- [ ] Create notification preferences
- [ ] Implement webhook support
- [ ] Add email tracking
- [ ] Write email tests

**Frontend Tasks**:
- [ ] Create notification center
- [ ] Implement real-time notifications (WebSocket)
- [ ] Add notification preferences UI
- [ ] Create email preview
- [ ] Implement notification history

**Deliverables**:
- ✅ Email system
- ✅ Notifications
- ✅ Webhooks

#### Week 20: Configuration & Settings

**Backend Tasks**:
- [ ] Create ConfigurationController
- [ ] Implement system settings service
- [ ] Add feature flags
- [ ] Create locale management
- [ ] Implement timezone handling
- [ ] Add currency configuration
- [ ] Create backup/restore endpoints
- [ ] Write configuration tests

**Frontend Tasks**:
- [ ] Create settings pages
- [ ] Implement feature flag UI
- [ ] Add locale selector
- [ ] Create system configuration UI
- [ ] Implement backup/restore UI

**Deliverables**:
- ✅ System configuration
- ✅ Feature flags
- ✅ Locale management

---

### 5.4 Phase 4: Testing, Migration & Deployment (Weeks 21-24)

#### Week 21: Integration Testing

**Tasks**:
- [ ] Write integration tests for all modules
- [ ] Create E2E tests (Selenium/Playwright)
- [ ] Perform load testing (JMeter/Gatling)
- [ ] Test API endpoints
- [ ] Validate business logic
- [ ] Test security scenarios
- [ ] Performance testing
- [ ] Fix identified issues

**Deliverables**:
- ✅ 80%+ integration test coverage
- ✅ E2E test suite
- ✅ Performance benchmarks

#### Week 22: Data Migration

**Tasks**:
- [ ] Create migration scripts (MariaDB → PostgreSQL)
- [ ] Implement data transformation logic
- [ ] Migrate users and authentication
- [ ] Migrate customers, projects, activities
- [ ] Migrate timesheets (largest dataset)
- [ ] Migrate invoices and rates
- [ ] Migrate metadata and preferences
- [ ] Validate migrated data
- [ ] Create rollback scripts
- [ ] Test migration on staging

**Migration Script Structure**:
```sql
-- Extract from MariaDB
SELECT * FROM kimai2_users INTO OUTFILE '/tmp/users.csv';

-- Transform (Python/Java script)
python transform_data.py

-- Load into PostgreSQL
COPY users FROM '/tmp/users_transformed.csv' CSV;
```

**Deliverables**:
- ✅ Complete data migration
- ✅ Data validation
- ✅ Rollback capability

#### Week 23: User Acceptance Testing (UAT)

**Tasks**:
- [ ] Deploy to staging environment
- [ ] Conduct user training
- [ ] Perform UAT with key users
- [ ] Collect feedback
- [ ] Fix critical issues
- [ ] Update documentation
- [ ] Create user guides
- [ ] Record demo videos

**Deliverables**:
- ✅ UAT sign-off
- ✅ User documentation
- ✅ Training materials

#### Week 24: Production Deployment

**Tasks**:
- [ ] Final production data migration
- [ ] Deploy backend to production
- [ ] Deploy frontend to production
- [ ] Configure load balancer
- [ ] Setup monitoring (Prometheus/Grafana)
- [ ] Configure logging (ELK stack)
- [ ] Setup alerts
- [ ] Perform smoke tests
- [ ] Monitor system health
- [ ] Provide hypercare support

**Deployment Checklist**:
- [ ] Database backup completed
- [ ] Migration scripts tested
- [ ] Rollback plan ready
- [ ] Monitoring configured
- [ ] SSL certificates installed
- [ ] DNS updated
- [ ] Load balancer configured
- [ ] Health checks passing
- [ ] Documentation updated
- [ ] Team notified

**Deliverables**:
- ✅ Production deployment
- ✅ System monitoring
- ✅ Go-live success

---

## 6. Technology Stack Details

### 6.1 Backend Dependencies (Maven)

```xml
<dependencies>
    <!-- Spring Boot -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-web</artifactId>
        <version>3.2.0</version>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-data-jpa</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-security</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-validation</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-mail</artifactId>
    </dependency>
    
    <!-- Database -->
    <dependency>
        <groupId>org.postgresql</groupId>
        <artifactId>postgresql</artifactId>
    </dependency>
    <dependency>
        <groupId>org.flywaydb</groupId>
        <artifactId>flyway-core</artifactId>
    </dependency>
    
    <!-- Security -->
    <dependency>
        <groupId>io.jsonwebtoken</groupId>
        <artifactId>jjwt-api</artifactId>
        <version>0.12.3</version>
    </dependency>
    <dependency>
        <groupId>org.springframework.security</groupId>
        <artifactId>spring-security-ldap</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.security.extensions</groupId>
        <artifactId>spring-security-saml2-core</artifactId>
        <version>2.0.0.M31</version>
    </dependency>
    
    <!-- API Documentation -->
    <dependency>
        <groupId>org.springdoc</groupId>
        <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
        <version>2.3.0</version>
    </dependency>
    
    <!-- Mapping -->
    <dependency>
        <groupId>org.mapstruct</groupId>
        <artifactId>mapstruct</artifactId>
        <version>1.5.5.Final</version>
    </dependency>
    
    <!-- Document Generation -->
    <dependency>
        <groupId>com.itextpdf</groupId>
        <artifactId>itext7-core</artifactId>
        <version>8.0.2</version>
    </dependency>
    <dependency>
        <groupId>org.apache.poi</groupId>
        <artifactId>poi-ooxml</artifactId>
        <version>5.2.5</version>
    </dependency>
    <dependency>
        <groupId>com.opencsv</groupId>
        <artifactId>opencsv</artifactId>
        <version>5.9</version>
    </dependency>
    
    <!-- Utilities -->
    <dependency>
        <groupId>org.projectlombok</groupId>
        <artifactId>lombok</artifactId>
    </dependency>
    <dependency>
        <groupId>com.google.zxing</groupId>
        <artifactId>core</artifactId>
        <version>3.5.2</version>
    </dependency>
    
    <!-- Testing -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-test</artifactId>
        <scope>test</scope>
    </dependency>
    <dependency>
        <groupId>org.testcontainers</groupId>
        <artifactId>postgresql</artifactId>
        <scope>test</scope>
    </dependency>
</dependencies>
```

### 6.2 Frontend Dependencies (package.json)

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "@reduxjs/toolkit": "^2.0.1",
    "react-redux": "^9.0.4",
    "@mui/material": "^5.15.0",
    "@mui/icons-material": "^5.15.0",
    "@emotion/react": "^11.11.1",
    "@emotion/styled": "^11.11.0",
    "axios": "^1.6.2",
    "date-fns": "^3.0.6",
    "recharts": "^2.10.3",
    "react-hook-form": "^7.49.2",
    "yup": "^1.3.3",
    "react-toastify": "^9.1.3",
    "react-big-calendar": "^1.8.5",
    "notistack": "^3.0.1"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@vitejs/plugin-react": "^4.2.1",
    "typescript": "^5.3.3",
    "vite": "^5.0.8",
    "eslint": "^8.55.0",
    "@typescript-eslint/eslint-plugin": "^6.14.0",
    "@typescript-eslint/parser": "^6.14.0",
    "prettier": "^3.1.1"
  }
}
```


---

## 7. Data Migration Strategy

### 7.1 Migration Approach

**Strategy**: Extract-Transform-Load (ETL)

```
MariaDB/MySQL → Transformation Layer → PostgreSQL
```

### 7.2 Migration Steps

#### Step 1: Schema Migration

**Create PostgreSQL Schema**:
```sql
-- New schema without kimai2_ prefix
CREATE TABLE users (
    id BIGSERIAL PRIMARY KEY,
    username VARCHAR(180) UNIQUE NOT NULL,
    email VARCHAR(180) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    enabled BOOLEAN DEFAULT true,
    roles JSONB NOT NULL,
    -- ... other fields
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Use JSONB for metadata instead of separate tables
CREATE TABLE projects (
    id BIGSERIAL PRIMARY KEY,
    customer_id BIGINT REFERENCES customers(id),
    name VARCHAR(150) NOT NULL,
    metadata JSONB,  -- Replaces project_meta table
    -- ... other fields
);
```

#### Step 2: Data Extraction

**Export from MariaDB**:
```bash
# Export all tables to CSV
mysqldump -u kimai -p kimai \
  --tab=/tmp/export \
  --fields-terminated-by=',' \
  --fields-enclosed-by='"' \
  --lines-terminated-by='\n'
```

#### Step 3: Data Transformation

**Transformation Script (Python)**:
```python
import pandas as pd
import json

# Transform users
users = pd.read_csv('/tmp/export/kimai2_users.csv')
users['roles'] = users['roles'].apply(lambda x: json.dumps(x.split(',')))
users.to_csv('/tmp/transformed/users.csv', index=False)

# Transform metadata tables into JSONB
projects = pd.read_csv('/tmp/export/kimai2_projects.csv')
project_meta = pd.read_csv('/tmp/export/kimai2_projects_meta.csv')

# Merge metadata into JSONB column
metadata_dict = project_meta.groupby('project_id').apply(
    lambda x: dict(zip(x['name'], x['value']))
).to_dict()

projects['metadata'] = projects['id'].map(
    lambda x: json.dumps(metadata_dict.get(x, {}))
)
projects.to_csv('/tmp/transformed/projects.csv', index=False)
```

#### Step 4: Data Loading

**Load into PostgreSQL**:
```sql
-- Load users
COPY users FROM '/tmp/transformed/users.csv' 
WITH (FORMAT CSV, HEADER true);

-- Load customers
COPY customers FROM '/tmp/transformed/customers.csv' 
WITH (FORMAT CSV, HEADER true);

-- Load projects
COPY projects FROM '/tmp/transformed/projects.csv' 
WITH (FORMAT CSV, HEADER true);

-- Load timesheets (largest table - batch load)
COPY timesheets FROM '/tmp/transformed/timesheets.csv' 
WITH (FORMAT CSV, HEADER true);
```

#### Step 5: Data Validation

**Validation Queries**:
```sql
-- Count validation
SELECT 'users' as table_name, COUNT(*) FROM users
UNION ALL
SELECT 'customers', COUNT(*) FROM customers
UNION ALL
SELECT 'projects', COUNT(*) FROM projects
UNION ALL
SELECT 'timesheets', COUNT(*) FROM timesheets;

-- Referential integrity check
SELECT COUNT(*) FROM timesheets t
LEFT JOIN users u ON t.user_id = u.id
WHERE u.id IS NULL;  -- Should be 0

-- Data quality checks
SELECT COUNT(*) FROM timesheets 
WHERE duration < 0;  -- Should be 0
```

### 7.3 Migration Timeline

**Estimated Duration**: 8-12 hours (depending on data volume)

```
Hour 1-2:   Schema creation and validation
Hour 3-4:   Data extraction from MariaDB
Hour 5-6:   Data transformation
Hour 7-10:  Data loading (timesheets take longest)
Hour 11-12: Validation and verification
```

### 7.4 Rollback Plan

**Backup Strategy**:
```bash
# Before migration
pg_dump -U postgres kimai_new > /backup/pre_migration.sql
mysqldump -u kimai -p kimai > /backup/mariadb_backup.sql

# Rollback if needed
psql -U postgres kimai_new < /backup/pre_migration.sql
```

---

## 8. Risk Assessment & Mitigation

### 8.1 Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Data Loss During Migration** | Medium | Critical | - Multiple backups<br>- Dry run migrations<br>- Validation scripts<br>- Rollback plan |
| **Performance Degradation** | Medium | High | - Load testing<br>- Query optimization<br>- Proper indexing<br>- Caching strategy |
| **Integration Failures (LDAP/SAML)** | Medium | High | - Early integration testing<br>- Fallback to internal auth<br>- Comprehensive testing |
| **Missing Features** | High | Medium | - Feature parity checklist<br>- Prioritization<br>- Phased rollout |
| **Security Vulnerabilities** | Low | Critical | - Security audit<br>- Penetration testing<br>- Code review<br>- OWASP compliance |
| **Browser Compatibility** | Low | Medium | - Cross-browser testing<br>- Progressive enhancement<br>- Polyfills |

### 8.2 Project Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Timeline Overrun** | High | High | - Buffer time (20%)<br>- Agile sprints<br>- Regular reviews<br>- Scope management |
| **Resource Unavailability** | Medium | High | - Cross-training<br>- Documentation<br>- Knowledge sharing<br>- Backup resources |
| **Scope Creep** | High | Medium | - Strict change control<br>- MVP focus<br>- Backlog management |
| **User Resistance** | Medium | Medium | - Early involvement<br>- Training<br>- Change management<br>- Feedback loops |
| **Budget Overrun** | Medium | High | - Detailed estimates<br>- Regular tracking<br>- Contingency fund |

### 8.3 Business Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Business Disruption** | Low | Critical | - Minimal downtime<br>- Weekend deployment<br>- Quick rollback<br>- Communication plan |
| **Data Compliance Issues** | Low | Critical | - GDPR compliance<br>- Data audit<br>- Legal review |
| **Loss of Productivity** | Medium | High | - Comprehensive training<br>- User guides<br>- Support team<br>- Gradual rollout |

---

## 9. Timeline & Milestones

### 9.1 Gantt Chart (24 Weeks)

```
Week  1: ████ Project Setup
Week  2: ████ Core Domain Models
Week  3: ████ Authentication
Week  4: ████ API Foundation
Week  5: ████ Time Tracking (Backend)
Week  6: ████ Time Tracking (Frontend)
Week  7: ████ Time Tracking (Testing)
Week  8: ████ Project Management (Backend)
Week  9: ████ Project Management (Frontend)
Week 10: ████ Project Management (Testing)
Week 11: ████ Rate Calculation (Backend)
Week 12: ████ Rate Calculation (Frontend)
Week 13: ████ User & Team (Backend)
Week 14: ████ User & Team (Frontend)
Week 15: ████ Financial Module (Backend)
Week 16: ████ Financial Module (Frontend)
Week 17: ████ Reporting Module
Week 18: ████ Export & Import
Week 19: ████ Notifications & Email
Week 20: ████ Configuration & Settings
Week 21: ████ Integration Testing
Week 22: ████ Data Migration
Week 23: ████ UAT
Week 24: ████ Production Deployment
```

### 9.2 Key Milestones

| Milestone | Week | Deliverable | Success Criteria |
|-----------|------|-------------|------------------|
| **M1: Foundation Complete** | 4 | Infrastructure & Auth | - Running apps<br>- Auth working<br>- API docs |
| **M2: Core Features** | 10 | Time Tracking & Projects | - CRUD operations<br>- Timer working<br>- 80% test coverage |
| **M3: Advanced Features** | 16 | Rates & Invoicing | - Rate calculation<br>- Invoice generation<br>- PDF export |
| **M4: Feature Complete** | 20 | All modules done | - All features implemented<br>- Integration tests pass |
| **M5: Migration Ready** | 22 | Data migrated | - Data validated<br>- No data loss |
| **M6: Go Live** | 24 | Production deployment | - System stable<br>- Users trained<br>- Monitoring active |

### 9.3 Critical Path

```
Setup → Auth → Time Tracking → Rate Calculation → Data Migration → Deployment
```

**Critical Dependencies**:
1. Authentication must be complete before any feature development
2. Core entities must be done before rate calculation
3. All features must be complete before data migration
4. UAT must pass before production deployment

---

## 10. Resource Requirements

### 10.1 Team Structure

**Minimum Team**: 5-6 people

| Role | Count | Responsibilities | Skills Required |
|------|-------|------------------|-----------------|
| **Tech Lead** | 1 | Architecture, code review, technical decisions | Java, Spring Boot, React, PostgreSQL |
| **Backend Developer** | 2 | Spring Boot development, API design | Java 17, Spring Boot, JPA, PostgreSQL |
| **Frontend Developer** | 2 | React development, UI/UX | React, TypeScript, Material-UI, Redux |
| **QA Engineer** | 1 | Testing, automation, quality assurance | Selenium, JUnit, Integration testing |
| **DevOps Engineer** | 0.5 | CI/CD, deployment, monitoring | Docker, Kubernetes, CI/CD |
| **Product Owner** | 0.5 | Requirements, prioritization, UAT | Domain knowledge, Agile |

**Total**: 6.5 FTE

### 10.2 Infrastructure Requirements

**Development Environment**:
- Developer laptops (6x)
- Development database server
- Git repository (GitHub/GitLab)
- CI/CD server (Jenkins/GitHub Actions)
- Code quality tools (SonarQube)

**Staging Environment**:
- Application server (4 CPU, 8GB RAM)
- PostgreSQL server (4 CPU, 16GB RAM)
- Load balancer
- Monitoring tools

**Production Environment**:
- Application servers (2x: 8 CPU, 16GB RAM each)
- PostgreSQL server (8 CPU, 32GB RAM)
- Load balancer
- Monitoring & logging infrastructure
- Backup storage

### 10.3 Budget Estimate

| Category | Cost (USD) | Notes |
|----------|------------|-------|
| **Personnel** (6 months) | $300,000 - $450,000 | Based on team size and rates |
| **Infrastructure** | $5,000 - $10,000 | Cloud hosting, tools |
| **Software Licenses** | $2,000 - $5,000 | IDEs, tools, monitoring |
| **Training** | $5,000 - $10,000 | Team training, certifications |
| **Contingency** (20%) | $62,000 - $95,000 | Buffer for unknowns |
| **Total** | **$374,000 - $570,000** | |

---

## 11. Testing Strategy

### 11.1 Testing Pyramid

```
        /\
       /E2E\         10% - End-to-End Tests
      /------\
     /Integr-\       30% - Integration Tests
    /----------\
   /Unit Tests \     60% - Unit Tests
  /--------------\
```

### 11.2 Test Coverage Goals

| Layer | Target Coverage | Tools |
|-------|----------------|-------|
| **Unit Tests** | 80%+ | JUnit 5, Mockito, Jest |
| **Integration Tests** | 70%+ | Spring Boot Test, TestContainers |
| **E2E Tests** | Critical paths | Selenium, Playwright |
| **API Tests** | 100% endpoints | REST Assured, Postman |
| **Performance Tests** | Key scenarios | JMeter, Gatling |

### 11.3 Test Types

**Backend Testing**:
```java
// Unit Test Example
@Test
void shouldCalculateTimesheetDuration() {
    Timesheet timesheet = new Timesheet();
    timesheet.setBegin(LocalDateTime.of(2024, 1, 1, 9, 0));
    timesheet.setEnd(LocalDateTime.of(2024, 1, 1, 17, 0));
    
    int duration = durationCalculator.calculate(timesheet);
    
    assertEquals(28800, duration); // 8 hours in seconds
}

// Integration Test Example
@SpringBootTest
@AutoConfigureTestDatabase
class TimesheetControllerIntegrationTest {
    @Test
    void shouldCreateTimesheet() {
        // Test with real database
    }
}
```

**Frontend Testing**:
```typescript
// Component Test Example
describe('TimesheetForm', () => {
  it('should submit timesheet', async () => {
    render(<TimesheetForm />);
    // Test component behavior
  });
});

// E2E Test Example
test('user can create timesheet', async ({ page }) => {
  await page.goto('/timesheet');
  await page.click('button:has-text("New Entry")');
  // ... test flow
});
```

### 11.4 Test Automation

**CI/CD Pipeline**:
```yaml
# GitHub Actions Example
name: CI/CD Pipeline

on: [push, pull_request]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up JDK 17
        uses: actions/setup-java@v3
        with:
          java-version: '17'
      - name: Run tests
        run: mvn test
      - name: Code coverage
        run: mvn jacoco:report
  
  frontend-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Node
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install dependencies
        run: npm install
      - name: Run tests
        run: npm test
      - name: Build
        run: npm run build
```

---

## 12. Deployment Strategy

### 12.1 Deployment Architecture

**Production Setup**:
```
                    ┌──────────────┐
                    │ Load Balancer│
                    │   (Nginx)    │
                    └──────┬───────┘
                           │
            ┌──────────────┴──────────────┐
            │                             │
    ┌───────▼────────┐          ┌────────▼───────┐
    │  Spring Boot   │          │  Spring Boot   │
    │   Instance 1   │          │   Instance 2   │
    └───────┬────────┘          └────────┬───────┘
            │                             │
            └──────────────┬──────────────┘
                           │
                  ┌────────▼─────────┐
                  │   PostgreSQL     │
                  │   (Primary)      │
                  └────────┬─────────┘
                           │
                  ┌────────▼─────────┐
                  │   PostgreSQL     │
                  │   (Replica)      │
                  └──────────────────┘
```

### 12.2 Deployment Steps

**Pre-Deployment**:
1. [ ] Code freeze
2. [ ] Final testing on staging
3. [ ] Database backup
4. [ ] Rollback plan ready
5. [ ] Team briefing
6. [ ] Maintenance window scheduled

**Deployment**:
1. [ ] Enable maintenance mode
2. [ ] Stop old application
3. [ ] Run database migrations
4. [ ] Deploy new backend
5. [ ] Deploy new frontend
6. [ ] Run smoke tests
7. [ ] Disable maintenance mode
8. [ ] Monitor system

**Post-Deployment**:
1. [ ] Verify all services running
2. [ ] Check logs for errors
3. [ ] Monitor performance metrics
4. [ ] User acceptance verification
5. [ ] Update documentation
6. [ ] Team debrief

### 12.3 Rollback Plan

**Rollback Triggers**:
- Critical bugs affecting core functionality
- Data corruption
- Performance degradation > 50%
- Security vulnerabilities
- System unavailability > 15 minutes

**Rollback Steps**:
```bash
# 1. Stop new application
docker-compose down

# 2. Restore database
psql -U postgres kimai < /backup/pre_migration.sql

# 3. Start old application
docker-compose -f docker-compose.old.yml up -d

# 4. Verify system
curl http://localhost/api/health
```

### 12.4 Monitoring & Alerting

**Metrics to Monitor**:
- Application health (uptime, response time)
- Database performance (query time, connections)
- API response times
- Error rates
- Memory and CPU usage
- Disk space
- Active users

**Alerting Rules**:
- Response time > 2 seconds
- Error rate > 1%
- CPU usage > 80%
- Memory usage > 85%
- Disk space < 20%
- Database connections > 80% of pool

**Tools**:
- Prometheus + Grafana (metrics)
- ELK Stack (logging)
- PagerDuty (alerting)
- New Relic / DataDog (APM)

---

## 13. Success Criteria

### 13.1 Technical Success Criteria

- [ ] All core features implemented
- [ ] 80%+ test coverage
- [ ] API response time < 200ms (p95)
- [ ] Zero data loss during migration
- [ ] All security requirements met
- [ ] Performance benchmarks met
- [ ] Documentation complete

### 13.2 Business Success Criteria

- [ ] User acceptance achieved
- [ ] Training completed
- [ ] No critical bugs in production
- [ ] System uptime > 99.5%
- [ ] User productivity maintained
- [ ] Positive user feedback
- [ ] ROI targets met

### 13.3 Quality Gates

**Phase 1 Gate**:
- Infrastructure setup complete
- Authentication working
- API documentation available

**Phase 2 Gate**:
- Core features implemented
- Integration tests passing
- Performance acceptable

**Phase 3 Gate**:
- All features complete
- UAT passed
- Data migration successful

**Go-Live Gate**:
- All success criteria met
- Stakeholder approval
- Support team ready

---

## 14. Post-Migration Support

### 14.1 Hypercare Period (4 weeks)

**Week 1-2**: Intensive support
- 24/7 on-call team
- Daily system health checks
- Immediate bug fixes
- User support hotline

**Week 3-4**: Reduced support
- Business hours support
- Weekly health checks
- Bug fix prioritization
- User feedback collection

### 14.2 Knowledge Transfer

**Documentation**:
- System architecture document
- API documentation
- User guides
- Admin guides
- Troubleshooting guides
- Runbooks

**Training**:
- Developer training (2 days)
- Admin training (1 day)
- User training (0.5 day)
- Support team training (1 day)

### 14.3 Continuous Improvement

**Post-Launch Activities**:
- Performance optimization
- Feature enhancements
- Bug fixes
- Security updates
- User feedback implementation
- Technical debt reduction

---

## 15. Appendices

### Appendix A: Entity Mapping

| PHP Entity | Java Entity | Changes |
|------------|-------------|---------|
| User | User | Roles as JSONB |
| Customer | Customer | Metadata as JSONB |
| Project | Project | Metadata as JSONB |
| Activity | Activity | Metadata as JSONB |
| Timesheet | Timesheet | Metadata as JSONB |
| Invoice | Invoice | Metadata as JSONB |
| Team | Team | No changes |
| Tag | Tag | No changes |

### Appendix B: API Endpoint Mapping

| Old Endpoint | New Endpoint | Method | Notes |
|--------------|--------------|--------|-------|
| /api/timesheets | /api/v1/timesheets | GET | Pagination changed |
| /api/timesheets/{id} | /api/v1/timesheets/{id} | GET | Response format changed |
| /api/customers | /api/v1/customers | GET | Filtering changed |
| /api/projects | /api/v1/projects | GET | Includes changed |

### Appendix C: Configuration Mapping

| PHP Config | Java Config | Location |
|------------|-------------|----------|
| .env | application.yml | src/main/resources |
| config/packages | @Configuration | src/main/java/config |
| services.yaml | @Service | Annotations |

### Appendix D: Glossary

- **MVP**: Minimum Viable Product
- **UAT**: User Acceptance Testing
- **ETL**: Extract, Transform, Load
- **JSONB**: JSON Binary (PostgreSQL)
- **JPA**: Java Persistence API
- **DTO**: Data Transfer Object
- **SPA**: Single Page Application

---

## Document Control

**Version History**:
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-03-17 | System Architect | Initial version |

**Approval**:
- [ ] Technical Lead
- [ ] Product Owner
- [ ] Project Manager
- [ ] Stakeholders

**Next Review**: 2026-04-17

---

**END OF MIGRATION PLAN**

