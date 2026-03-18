# Kimai Documentation Index

This directory contains comprehensive technical documentation for the Kimai time tracking system.

## 📚 Available Documentation

### 1. [Domain Specification](domain-spec.md)
**Purpose**: Detailed domain model and technical specification

**Contents**:
- Domain models and bounded contexts
- Core entities with attributes and relationships
- Complete REST API endpoint reference
- Business workflows and processes
- Service layer architecture
- Data model relationships
- Complete entity list (29 entities)
- Technology stack details
- Design patterns used
- Security model

**Target Audience**: Developers, Technical Leads, System Integrators

**Size**: 1,039 lines | 27KB

---

### 2. [System Architecture](system-architecture.md)
**Purpose**: High-level system architecture and design

**Contents**:
- Executive summary and system overview
- Architectural principles and patterns
- System context and external integrations
- Layered architecture (Presentation, Application, Domain, Infrastructure)
- Component architecture with detailed breakdowns
- Data architecture and database design
- Integration architecture (REST API, LDAP, SAML, Email)
- Security architecture and controls
- Deployment architecture (Traditional, Docker, Kubernetes)
- Performance and scalability strategies
- Complete technology stack
- Quality attributes
- Future considerations

**Target Audience**: System Architects, DevOps Engineers, Technical Managers

**Size**: 1,135 lines | 30KB

---

### 3. [Local Setup Guide](LOCAL_SETUP.md)
**Purpose**: Complete guide for local development setup

**Contents**:
- Prerequisites and requirements
- Installation steps
- Database setup (MariaDB, MySQL, Docker)
- Environment configuration
- Dependency installation
- Frontend asset building
- Database initialization
- User creation
- Running the application
- Troubleshooting
- Development commands

**Target Audience**: Developers, Contributors

---

### 4. [Docker Setup Guide](DOCKER_SETUP.md)
**Purpose**: Detailed Docker deployment documentation

**Contents**:
- Docker Compose configuration
- Service descriptions
- Manual setup steps
- Management commands
- Database access
- Volume management
- Environment variables
- Troubleshooting
- Production considerations

**Target Audience**: DevOps Engineers, System Administrators

---

### 5. [Quick Start Guide](QUICKSTART.md)
**Purpose**: Quick reference for common operations

**Contents**:
- One-command setup
- Using Makefile
- Using Docker Compose
- Common commands
- Service information

**Target Audience**: All users

---

### 6. [Docker README](README_DOCKER.md)
**Purpose**: Comprehensive Docker setup and usage guide

**Contents**:
- Quick start instructions
- Three setup methods
- Common commands
- Service ports and credentials
- Management operations
- Updates and cleanup
- Troubleshooting
- Tips and best practices

**Target Audience**: Docker users, DevOps Engineers

---

### 7. [Setup Summary](SETUP_SUMMARY.md)
**Purpose**: Overview of all setup files and scripts

**Contents**:
- Created files description
- Build scripts
- Docker configuration
- Documentation index
- Quick start options

**Target Audience**: New users, Quick reference

---

### 8. [Fixes Applied](FIXES_APPLIED.md)
**Purpose**: Documentation of issues fixed during setup

**Contents**:
- MariaDB version format fix
- PHP memory limit increase
- Docker Compose version update
- Password validation fix
- Current configuration

**Target Audience**: Troubleshooters, Maintainers

---

## 🗂️ Documentation Structure

```
docs/
├── README.md                    # This file - Documentation index
├── domain-spec.md              # Domain specification (27KB)
├── system-architecture.md      # System architecture (30KB)
├── LOCAL_SETUP.md              # Local development setup
├── DOCKER_SETUP.md             # Docker deployment guide
├── QUICKSTART.md               # Quick reference
├── README_DOCKER.md            # Docker comprehensive guide
├── SETUP_SUMMARY.md            # Setup files overview
└── FIXES_APPLIED.md            # Issues and fixes log
```

---

## 🎯 Quick Navigation

### For Developers
1. Start with [Local Setup Guide](LOCAL_SETUP.md)
2. Review [Domain Specification](domain-spec.md) for API and entities
3. Check [System Architecture](system-architecture.md) for design patterns

### For Architects
1. Read [System Architecture](system-architecture.md) first
2. Review [Domain Specification](domain-spec.md) for detailed models
3. Check deployment options in [Docker Setup](DOCKER_SETUP.md)

### For DevOps
1. Start with [Docker Setup Guide](DOCKER_SETUP.md)
2. Review [System Architecture](system-architecture.md) deployment section
3. Use [Quick Start](QUICKSTART.md) for reference

### For Quick Setup
1. Use [Quick Start Guide](QUICKSTART.md)
2. Run `./setup-docker.sh` or `make setup`
3. Access http://localhost:8080

---

## 📊 Documentation Statistics

| Document | Lines | Size | Last Updated |
|----------|-------|------|--------------|
| domain-spec.md | 1,039 | 27KB | 2026-03-16 |
| system-architecture.md | 1,135 | 30KB | 2026-03-16 |
| LOCAL_SETUP.md | ~400 | 11KB | 2026-03-16 |
| DOCKER_SETUP.md | ~200 | 4KB | 2026-03-16 |
| README_DOCKER.md | ~300 | 5KB | 2026-03-16 |

**Total Documentation**: ~3,000+ lines | ~80KB

---

## 🔄 Document Maintenance

### Update Frequency
- **System Architecture**: Quarterly or on major changes
- **Domain Specification**: On entity or API changes
- **Setup Guides**: On configuration changes
- **Quick References**: As needed

### Version Control
All documentation is version controlled in Git alongside the codebase.

### Contributing
When updating documentation:
1. Keep formatting consistent
2. Update table of contents
3. Update this index if adding new documents
4. Include date in document metadata

---

## 📞 Additional Resources

- **Official Documentation**: https://www.kimai.org/documentation/
- **API Documentation**: https://www.kimai.org/documentation/rest-api.html
- **GitHub Repository**: https://github.com/kimai/kimai
- **Community Forum**: https://github.com/kimai/kimai/discussions

---

**Last Updated**: 2026-03-16  
**Kimai Version**: 2.51.0  
**Documentation Version**: 1.0

---

### 9. [Migration Plan](MIGRATION_PLAN.md) ⭐ NEW
**Purpose**: Complete migration plan from PHP/Symfony to Java/Spring Boot + React

**Contents**:
- Executive summary and migration overview
- Current system analysis (1,024 PHP files)
- Target architecture (Modular Monolith)
- 24-week detailed migration plan
- Technology stack mapping
- Data migration strategy (MariaDB → PostgreSQL)
- Risk assessment and mitigation
- Timeline with milestones
- Resource requirements (6.5 FTE)
- Budget estimate ($374K-$570K)
- Testing strategy
- Deployment strategy
- Success criteria

**Target Audience**: Stakeholders, Project Managers, Technical Leads

**Size**: 1,920 lines | 53KB

---

### 10. [Migration Summary](MIGRATION_SUMMARY.md) ⭐ NEW
**Purpose**: Executive summary of migration plan

**Contents**:
- Quick overview
- Key decisions
- Timeline summary
- Budget summary
- Risk summary
- Next steps

**Target Audience**: Executives, Stakeholders

**Size**: ~200 lines

---

## 📊 Updated Documentation Statistics

| Document | Lines | Size | Last Updated |
|----------|-------|------|--------------|
| domain-spec.md | 1,039 | 27KB | 2026-03-16 |
| system-architecture.md | 1,135 | 30KB | 2026-03-16 |
| **MIGRATION_PLAN.md** | **1,920** | **53KB** | **2026-03-17** |
| MIGRATION_SUMMARY.md | ~200 | 6KB | 2026-03-17 |
| LOCAL_SETUP.md | ~400 | 11KB | 2026-03-16 |
| DOCKER_SETUP.md | ~200 | 4KB | 2026-03-16 |
| README_DOCKER.md | ~300 | 5KB | 2026-03-16 |

**Total Documentation**: ~5,200+ lines | ~140KB

---

**Last Updated**: 2026-03-17  
**Kimai Version**: 2.51.0  
**Documentation Version**: 1.1
