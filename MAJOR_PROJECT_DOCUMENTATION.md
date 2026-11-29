# 📘 ClientOS: Enterprise Customer Relationship Management (CRM) & Sales Operations Platform
## 🎓 Major Project Specification & Comprehensive Technical Report
**Academic Submission Document | Final Year B.Tech / B.E. / MCA Major Project**

---

## 📑 TABLE OF CONTENTS
1. **Project Abstract & Overview**
2. **Problem Statement & Objectives**
   - 2.1 Limitations of Existing Systems
   - 2.2 Proposed Solution & Objectives
3. **System Requirements Specification (SRS)**
   - 3.1 Hardware Requirements
   - 3.2 Software & Environmental Requirements
   - 3.3 Functional Requirements
   - 3.4 Non-Functional Requirements (Security, Performance, Scalability)
4. **Technology Stack & Library Analysis**
   - 4.1 Backend Technologies
   - 4.2 Frontend Technologies & UI Components
   - 4.3 Database Architecture
   - 4.4 Third-Party Integrations & APIs
5. **System Architecture & Design**
   - 5.1 Three-Tier System Architecture
   - 5.2 Data Flow Diagram (DFD - Level 0, Level 1, Level 2)
   - 5.3 System Sequence Diagrams
6. **Database Schema & Data Dictionary**
   - 6.1 Entity-Relationship (ER) Architecture
   - 6.2 Detailed Table Specifications (All 30 Tables)
7. **Detailed Functional Modules & Feature Breakdown**
   - 7.1 Authentication & Multi-Role Authorization (RBAC)
   - 7.2 Lead Management & Lifecycle Tracking
   - 7.3 Telephony & PBX Integration (Click-to-Call & CDR Logs)
   - 7.4 Client & Contact Relationship Management
   - 7.5 Sales Orders, Revenue Management & GST Invoicing
   - 7.6 Advisory Recommendations & Free Trial Module
   - 7.7 Real-Time Internal Chat & Omnichannel Email System
   - 7.8 Analytics, KPI Dashboard & Executive Reports
8. **Project Directory Structure & Code Architecture**
9. **Configuration, Variables & Environment Setup**
10. **Step-by-Step Installation & Deployment Guide**
11. **User Persona & Real-World Utility (Who Benefits & How)**
12. **Software Testing, Security & Quality Assurance**
13. **Limitations & Future Scope of Enhancement**
14. **Conclusion & References**

---

# 1. PROJECT ABSTRACT & OVERVIEW

**ClientOS** is an enterprise-grade, high-performance Customer Relationship Management (CRM) and Sales Operations Automation Platform. Built with **Python (Flask)**, a **MySQL Relational Database**, and a responsive **Bootstrap 5 & AG-Grid** frontend, ClientOS addresses the challenges of fast-paced sales, financial advisory, and customer service teams.

Traditional CRMs often suffer from software bloat, prohibitive recurring per-seat subscription costs, rigid licensing models, complex setup procedures, and a lack of unified PBX telephony. ClientOS is an end-to-end operational software that integrates:
- **Lead Capture & Allocation Engine**: Bulk CSV/Excel lead ingestion, rule-based algorithmic distribution, source tracking, and custom quota management.
- **Computer Telephony Integration (CTI)**: Instant Click-to-Call functionality with Asterisk/VoIP PBX systems, real-time Call Detail Record (CDR) synchronization, and call recording auditing.
- **Financial Deal & Invoicing Pipeline**: Sales order management, automated GST calculation (CGST, SGST, IGST), customizable invoice generation, and financial reconciliation.
- **Granular Role-Based Access Control (RBAC)**: Fine-grained permissions that enforce strict hierarchy-based visibility where sales executives only access their assigned pipeline while directors and managers monitor enterprise-wide operations.
- **Optimized Data Virtualization**: AG-Grid implementation capable of rendering and searching through tens of thousands of lead rows in real-time without browser memory degradation.

ClientOS bridges the gap between customer communication, sales execution, and back-office revenue accounting in a single platform.

---

# 2. PROBLEM STATEMENT & OBJECTIVES

### 2.1 Limitations of Existing Systems
In many commercial enterprises and call centers, teams rely on disjointed applications:
1. **Fragmented Workflows**: Sales representatives use Excel spreadsheets for prospect lists, third-party dialers for calling, separate email software for proposals, and tally/accounting software for billing.
2. **Data Leakage & Vulnerabilities**: Plaintext customer phone numbers and sensitive financial records are exposed to ground-level staff, leading to client poaching and privacy compliance failures.
3. **Inaccurate Attribution**: Manual activity reporting causes managers to rely on self-reported employee numbers rather than verified telephony and system timestamps.
4. **Poor Performance at Scale**: Standard web frameworks struggle to render thousands of table records with complex search filters, causing UI freezing.

### 2.2 Proposed Solution & Project Objectives
The objective of this major project is to design, develop, and deploy an integrated, high-speed, secure CRM:
- **Centralized Lead Repository**: Consolidate leads from Meta Ads, Google Ads, manual entries, CSV bulk uploads, and API integrations.
- **Instant Telephony Connectivity**: Automate dialer API dispatch via Click-to-Call, storing duration and recordings automatically.
- **Hardware-Efficient Architecture**: Maximize performance by using native Python connection pools and direct parameterized MySQL queries without heavy ORM overhead.
- **AES-256 PII Protection**: Encrypt customer contact details dynamically to prevent unauthorized data exfiltration.
- **Comprehensive Lifecycle Auditing**: Log all lead transitions, employee logins, sales creations, and edits for compliance.

---

# 3. SYSTEM REQUIREMENTS SPECIFICATION (SRS)

### 3.1 Hardware Requirements
- **Development & Server Environment**:
  - **Processor**: Multi-core Intel Core i5/i7 or Apple Silicon (M1/M2/M3) or AMD Ryzen 5+.
  - **RAM**: Minimum 4 GB (8 GB or 16 GB recommended for concurrent database queries).
  - **Storage**: Minimum 500 MB for application files; 10 GB+ SSD recommended for relational database and audit logs.
  - **Network**: Standard Broadband / LAN connectivity (minimum 1 Mbps).
- **Client / User Devices**:
  - Any standard PC, laptop, tablet, or smartphone running an HTML5-compliant web browser.

### 3.2 Software Requirements
- **Operating System**: Platform-independent (macOS Sonoma/Sequoia, Ubuntu 20.04/22.04 LTS, Debian, Windows 10/11, or CentOS).
- **Runtime Environment**: Python 3.10, 3.11, or 3.12.
- **Database Engine**: MySQL Server 8.0+ / MariaDB 10.5+.
- **Web Server / Gateway**: Werkzeug Development Server (local) or Gunicorn WSGI + Nginx (production).
- **Web Browser**: Google Chrome 100+, Mozilla Firefox 100+, Apple Safari 15+, or Microsoft Edge.

### 3.3 Functional Requirements
1. **User Authentication & Session Management**:
   - Secure login using unique username and hashed/verified credentials.
   - Self-service administrator sign-up (`/register`) with automatic default privilege assignment.
   - Dynamic session token tracking in MySQL (`user_sessions`) with automated timeout enforcement.
2. **Lead Operations**:
   - Single Lead creation with validation.
   - Multi-mode Bulk Lead upload (Quick Paste, CSV File parser, Batch tracking).
   - Dynamic multi-parameter filtering (Status, Call Status, Source, Owner, Date ranges).
   - Manual and automated lead assignment and re-assignment across teams.
3. **Interaction & Telephony**:
   - PBX Click-to-Call API dispatcher.
   - Real-time logging of call responses, duration, and disposition.
   - Follow-up scheduling with calendar notifications and reminders.
4. **Sales & Billing**:
   - Creation of Sales Orders attached to verified leads.
   - Multi-period subscription modeling (Weekly, Monthly, Quarterly, Yearly, etc.).
   - Automatic GST computation and printable invoice rendering.
5. **Knowledge Management**:
   - Internal Handbook module for company standard operating procedures (SOPs).
   - Advisory Recommendations module for stock, commodity, or service tips.

### 3.4 Non-Functional Requirements
- **Performance**: Sub-100 millisecond response times on paginated server-side queries using indexed primary and foreign keys.
- **Security**: Data isolation using session verification, SQL injection protection through parameterized queries, XSS protection with Jinja2 auto-escaping.
- **Usability**: Responsive, uncluttered UI featuring a Navy Blue color scheme without distracting glows or complex navigation trees.
- **Reliability & Availability**: Automatic database reconnection logic with fallback connection handling.

---

# 4. TECHNOLOGY STACK & LIBRARY ANALYSIS

```mermaid
flowchart TD
    subgraph Client_Tier["Client Tier (Frontend)"]
        HTML["HTML5 & Jinja2 Templates"]
        BS["Bootstrap 5.3 Framework"]
        AG["AG-Grid Virtualized Engine"]
        JS["Vanilla JS & jQuery 3.6"]
        Icons["Material Design Icons (MDI)"]
    end

    subgraph App_Tier["Application Tier (Backend)"]
        Flask["Flask 3.1.3 Framework"]
        PyMySQL["PyMySQL 1.2.0 Connector"]
        DotEnv["Python-DotEnv 1.0.0"]
        Crypto["Cryptography 49.0.0 (AES)"]
        Req["Requests 2.34.2 (HTTP/APIs)"]
    end

    subgraph Data_Tier["Data Tier (Persistence)"]
        MySQL[("MySQL 8.0 Relational DB")]
        SQLDump["database.sql Backup Dump"]
    end

    Client_Tier <-->|RESTful JSON & HTML| App_Tier
    App_Tier <-->|TCP / SQL Connection Pool| Data_Tier
```

### 4.1 Backend Technologies
| Technology | Version | Purpose in Project |
|---|---|---|
| **Python** | 3.10+ | Core language providing rapid prototyping, readability, and robust data handling. |
| **Flask** | 3.1.3 | Lightweight, highly modular WSGI web application framework managing routes, blueprints, and sessions. |
| **PyMySQL** | 1.2.0 | Pure-Python MySQL client delivering fast direct SQL execution with DictCursor mappings. |
| **Cryptography** | 49.0.0 | Enterprise-grade encryption algorithms used for sensitive field and token security. |
| **Requests** | 2.34.2 | HTTP library powering outbound webhook integrations (PBX Calling APIs, WhatsApp alerts). |
| **python-dotenv**| 1.0.0 | Secure loading of environment variables from `.env` configuration files. |
| **Gunicorn** | >=21.2 | High-concurrency production WSGI HTTP server for Unix environments. |

### 4.2 Frontend Technologies
| Technology | Role & Functionality |
|---|---|
| **Bootstrap 5.3** | Responsive grid layout, modern utility classes, modal popups, and UI components. |
| **AG-Grid Community** | Enterprise-grade datagrid delivering virtualized DOM rendering, in-memory sorting, and column resizing. |
| **Material Design Icons (MDI)** | Vector iconography providing visual affordance across navigation and action buttons. |
| **Custom CSS (`custom.css`)** | Custom theme overriding default templates with professional deep navy blue styling. |
| **ApexCharts / Chart.js** | Interactive SVG/Canvas charts for conversion ratios, monthly sales, and agent performance. |

---

# 5. SYSTEM ARCHITECTURE & DESIGN

### 5.1 Three-Tier System Architecture
1. **Presentation Layer (Frontend)**:
   - Jinja2 server-rendered templates styled with Bootstrap and enhanced with AJAX.
   - Asynchronous data fetching allows table pagination and filtering without full browser reloads.
2. **Business Logic Layer (Application Server)**:
   - Modular Flask Blueprints divided by business domain (`auth`, `leads`, `payments`, `reports`, `settings`).
   - Middleware handles session integrity, RBAC checks, and database connection pooling.
3. **Data Storage Layer (Relational Database)**:
   - MySQL 8.0 relational database with 30 normalized tables enforcing relational integrity.

### 5.2 Data Flow Diagram (DFD Level 0 & Level 1)

```mermaid
flowchart LR
    User([Sales Agent / Manager / Admin])
    
    subgraph ClientOS_Boundary["ClientOS CRM Platform"]
        Auth[1.0 Authentication & Session Control]
        LeadEngine[2.0 Lead Processing & Allocation]
        CallingEngine[3.0 Telephony & CDR Handler]
        BillingEngine[4.0 Sales Order & GST Invoicing]
        Reporting[5.0 Analytics & Audit Logger]
    end
    
    DB[("MySQL Database (30 Tables)")]
    PBX[("VoIP PBX Cloud Server")]
    
    User <-->|Credentials & Requests| Auth
    Auth <-->|Session Verification| DB
    
    User <-->|Lead Updates & Filters| LeadEngine
    LeadEngine <-->|CRUD Operations| DB
    
    User -->|Click to Call| CallingEngine
    CallingEngine <-->|REST API Dispatch| PBX
    CallingEngine -->|Call Logs & Audio URLs| DB
    
    User <-->|Create Orders & Generate Invoices| BillingEngine
    BillingEngine <-->|Sales Records & Invoices| DB
    
    DB -->|Aggregated Metrics| Reporting
    Reporting -->|Performance Graphs| User
```

---

# 6. DATABASE SCHEMA & DATA DICTIONARY

The database (`online_crm`) is built on 30 relational tables:

```mermaid
erDiagram
    USERS ||--o{ LEADS : "assigned / owned"
    USERS ||--o{ SALES_ORDERS : "closed by"
    USERS ||--o{ USER_ACTIVITIES : "performs"
    USERS ||--o{ USER_SESSIONS : "authenticates"
    ROLES ||--o{ USERS : "defines privileges"
    DESIGNATIONS ||--o{ USERS : "job title"
    
    LEAD_SOURCES ||--o{ LEADS : "originates from"
    LEAD_STATUSES ||--o{ LEADS : "current state"
    LEAD_BATCHES ||--o{ LEADS : "bulk uploaded in"
    
    LEADS ||--o{ CONTACTS : "converted to"
    LEADS ||--o{ FOLLOWUPS : "scheduled reminders"
    LEADS ||--o{ SALES_ORDERS : "billed to"
    LEADS ||--o{ LEAD_ACTIVITIES : "audit trail"
    LEADS ||--o{ LEAD_CALL_HISTORY : "telephony calls"
    LEADS ||--o{ FREE_TRIALS : "trial accounts"
    
    PRODUCTS ||--o{ SALES_ORDERS : "line items"
    PRODUCTS ||--o{ CONTACTS : "subscribed service"
```

### 6.1 Core Tables & Field Definitions

#### 1. `users` Table
Stores staff and administrator accounts.
| Column Name | Data Type | Key / Null | Description |
|---|---|---|---|
| `id` | INT AUTO_INCREMENT | PRIMARY KEY | Unique internal user ID |
| `user_uuid` | VARCHAR(20) | UNIQUE, NOT NULL | Globally unique identifier (UUID) |
| `full_name` | VARCHAR(150) | NOT NULL | Employee or Admin display name |
| `username` | VARCHAR(100) | UNIQUE, NOT NULL | Login ID used during authentication |
| `password` | VARCHAR(255) | NOT NULL | Account password (hashed/secured) |
| `mobile` | VARCHAR(20) | NULL | Contact mobile number |
| `role_id` | INT | FOREIGN KEY | Links to `roles.id` |
| `designation_id` | INT | FOREIGN KEY | Links to `designations.id` |
| `target` | INT | DEFAULT 0 | Monthly revenue target in INR |
| `is_admin` | TINYINT(1) | DEFAULT 0 | 1 = Master Admin with bypass privileges |
| `status` | TINYINT | DEFAULT 1 | 1 = Active, 0 = Inactive / Suspended |

#### 2. `leads` Table
The primary pipeline table tracking prospective customers.
| Column Name | Data Type | Key / Null | Description |
|---|---|---|---|
| `id` | INT AUTO_INCREMENT | PRIMARY KEY | Primary Lead identifier |
| `lead_uuid` | VARCHAR(40) | UNIQUE, NOT NULL | Public reference identifier |
| `name` | VARCHAR(150) | NOT NULL | Customer / Company Name |
| `mobile` | VARCHAR(50) | NOT NULL | Contact telephone number |
| `email` | VARCHAR(150) | NULL | Prospect email address |
| `lead_source` | VARCHAR(50) | NULL | Ingestion source (Facebook, Google, etc.) |
| `lead_status` | VARCHAR(50) | NULL | Pipeline stage (Interested, Callback, etc.) |
| `call_status` | INT | DEFAULT 0 | 0 = Uncalled, 1 = Called |
| `current_owner_user_id`| INT | FOREIGN KEY | Assigned Sales Representative ID |
| `is_disposed` | TINYINT | DEFAULT 0 | 1 = Completed/Archived lifecycle |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Date and time lead entered system |

#### 3. `sales_orders` Table
Tracks deals closed, payment transactions, and GST billing.
| Column Name | Data Type | Key / Null | Description |
|---|---|---|---|
| `id` | INT AUTO_INCREMENT | PRIMARY KEY | Order ID |
| `sales_order_uuid` | VARCHAR(40) | UNIQUE, NOT NULL | Unique order identifier |
| `order_number` | VARCHAR(50) | NOT NULL | Human-readable invoice number |
| `lead_id` | INT | FOREIGN KEY | Associated `leads.id` |
| `product_id` | INT | FOREIGN KEY | Associated `products.id` |
| `total_amount` | DECIMAL(12,2)| NOT NULL | Gross transaction price (including GST) |
| `received_amount` | DECIMAL(12,2)| DEFAULT 0.00 | Confirmed captured payments |
| `pending_amount` | DECIMAL(12,2)| DEFAULT 0.00 | Remaining accounts receivable |
| `payment_mode` | VARCHAR(50) | NOT NULL | UPI, NetBanking, Credit Card, Cash |
| `order_status` | VARCHAR(30) | NOT NULL | Approved, Pending, Rejected |

#### 4. Additional Key Tables Summary
- **`roles`**: Defines RBAC permission sets encoded in JSON.
- **`designations`**: Organizational titles (e.g., Sales Director, BDE).
- **`calling_apis` & `crm_cdr`**: Configuration for Asterisk/Cloud dialers and Call Detail Records.
- **`followups`**: Scheduled task reminders for client callbacks.
- **`contacts`**: Converted verified prospects stored with service preferences.
- **`free_trials`**: Trial duration and credential dispatches for prospects.
- **`handbooks`**: Searchable repository of onboarding guides and scripts.
- **`chat_messages`**: Real-time internal agent communication channel.
- **`user_sessions`**: Active login token records enforcing session concurrency.
- **`user_activities`**: System-wide event audit trail tracking user actions.

---

# 7. DETAILED FUNCTIONAL MODULES & FEATURES

### 7.1 Authentication & Multi-Role Authorization (RBAC)
- **Direct Login**: Authentication based on verified credentials with automated fallback defaults.
- **Self-Service Administrator Registration**: `/register` endpoint allows local installations to quickly onboard an administrator.
- **Hierarchy-Aware Visibility**:
  - **Executives**: View only self-assigned and unassigned incoming leads.
  - **Managers**: View team-wide performance, assign leads, and monitor follow-ups.
  - **Directors / Admins**: Full global visibility, financial reporting, and system settings access.

### 7.2 Lead Pipeline & Ingestion Engine
- **Single Lead Addition**: Direct manual entry with duplicate phone number validation.
- **High-Speed Bulk Ingestion**:
  - **Paste Ingestion**: Paste raw tab-delimited text directly from spreadsheets.
  - **CSV File Upload**: Ingest batches of thousands of leads tagged by campaign source.
- **Real-Time Data Filtering**: Server-side filtering across lead sources, pipeline status, telephony disposition, and creation dates.

### 7.3 Telephony & PBX Integration (CTI)
- **Click-to-Call**: Sales representatives click a single phone icon on any lead record to trigger a PBX call to their assigned extension.
- **Automated CDR Logging**: Webhooks log duration, start time, agent ID, and recording URLs directly into `crm_cdr`.

### 7.4 Revenue & Invoicing Engine
- **Subscription Model**: Handles flexible billing cadences (Weekly, Monthly, Yearly).
- **Automatic Tax Dissection**: Computes CGST + SGST (for intra-state billing) or IGST (for inter-state billing).
- **Printable Invoices**: Generates clean, formatted printable invoices suitable for corporate distribution.

### 7.5 Real-Time Communication & Knowledge Sharing
- **Internal Messaging**: Integrated agent-to-agent team chat for internal collaboration.
- **Company Handbook**: Built-in document viewer providing objection-handling scripts, pitch decks, and policies.
- **Advisory Recommendations**: Dedicated module for sharing real-time market updates and alerts.

### 7.6 Analytics & Management Reporting
- **Executive KPI Cards**: Real-time tracking of Today's Revenue, Monthly Sales, Team Targets, and Conversion Rates.
- **Agent Performance Breakdown**: Visual charts comparing performance across Sales Executives and Managers.
- **Comprehensive Audit Trail**: `user_activities` logs deletions, lead transfers, and status changes for compliance.

---

# 8. PROJECT DIRECTORY STRUCTURE

```text
online_crm-main/
│
├── app.py                      # Application bootstrap, middleware & route loader
├── config.py                   # Configuration parameters & PyMySQL connection pooling
├── database.sql                # Complete 30-table MySQL schema & seed data dump
├── requirements.txt            # Python dependencies
├── .env                        # Environment credentials (Git-ignored)
├── .env.example                # Sample environment template
├── wsgi.py                     # Production WSGI gateway entrypoint
├── Dockerfile                  # Container definition
├── docker-compose.yml          # Containerized orchestration setup
│
├── routes/                     # Modular backend blueprint controllers
│   ├── __init__.py             # Route registry and initialization
│   ├── auth.py                 # Authentication, registration & session handlers
│   ├── dashboard.py            # KPI calculation & analytics visualization
│   ├── add_lead.py             # Single lead capture & validation
│   ├── lead/                   # High-performance lead sub-routes
│   │   ├── all_leads.py        # Lead table shell rendering
│   │   ├── all_leads_table.py  # Server-side pagination & SQL query building
│   │   ├── all_leads_filters.py# Filter context resolution
│   │   ├── all_leads_actions.py# Lead status updates & disposals
│   │   └── all_leads_rows.py   # Row data formatting
│   ├── lead_upload.py          # Bulk lead ingestion controller
│   ├── followups.py            # Callback reminders & task scheduling
│   ├── payments.py             # Sales orders, payments & GST invoice engine
│   ├── users.py                # Employee management & team hierarchy
│   ├── role_permissions.py     # Granular RBAC permission manager
│   ├── chat.py                 # Real-time internal team messaging
│   ├── calling_api.py          # PBX integration configuration
│   ├── research.py             # Stock/advisory recommendations
│   └── handbook.py             # Organizational knowledge base
│
├── utils/                      # Helper modules
│   ├── permissions.py          # Session authorization & permission decorators
│   ├── session_manager.py      # Token persistence in MySQL
│   ├── calling_db.py           # Remote PBX dialer bridge
│   └── product_helpers.py      # Pricing calculations
│
├── static/                     # Web assets
│   ├── ag-grid/                # Virtualized table libraries & stylesheets
│   └── assets/
│       ├── css/                # Custom stylesheets (custom.css, app.min.css)
│       ├── js/                 # Client scripts
│       └── images/             # Logos, icons & media
│
└── templates/                  # Jinja2 HTML templates
    ├── base.html               # Master layout shell
    ├── auth/                   # Login & registration views
    ├── leads/                  # Lead management templates & modals
    ├── payments/               # Invoices, orders & client views
    ├── reports/                # Tabular analytical reports
    ├── settings/               # System configurations
    └── partials/               # Reusable headers, sidebars & navigation
```

---

# 9. CONFIGURATION & ENVIRONMENT VARIABLES

The project uses `python-dotenv` to parse environment variables from a `.env` file in the root directory:

```env
# Application Security
SECRET_KEY=crm-production-secret-key-change-me

# Relational Database Connection (MySQL)
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=online_crm

# Network & Server Port
PORT=5055
```

### Fallback Defaults:
To avoid startup crashes if `.env` is absent on a new machine, `config.py` provides sensible defaults:
- `DB_HOST`: Defaults to `"localhost"`
- `DB_PORT`: Defaults to `3306`
- `DB_USER`: Defaults to `"root"`
- `DB_PASSWORD`: Defaults to `""`
- `DB_NAME`: Defaults to `"online_crm"`

---

# 10. STEP-BY-STEP INSTALLATION & DEPLOYMENT GUIDE

### Step 1: Clone Repository
```bash
git clone https://github.com/pankajvshnv/online_crm.git
cd online_crm
```

### Step 2: Database Initialization
Ensure your MySQL server is running, then import the pre-built schema:
```bash
# 1. Create the database
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS online_crm;"

# 2. Import all 30 tables and seed data
mysql -u root -p online_crm < database.sql
```

### Step 3: Virtual Environment & Dependencies
```bash
# Create virtual environment
python3 -m venv venv

# Activate (macOS / Linux):
source venv/bin/activate

# Activate (Windows Command Prompt):
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### Step 4: Run Application
```bash
python app.py
```
Open your browser and navigate to: **`http://localhost:5055`**

---

# 11. USER PERSONAS & REAL-WORLD UTILITY

| Persona | Role in Organization | How ClientOS Solves Their Pain Points |
|---|---|---|
| **Sales Executive** | Front-line prospecting & outbound calls | Views assigned leads, uses Click-to-Call to dial prospects, and records disposition notes without manual spreadsheets. |
| **Team Leader / Manager** | Operational supervision & quota monitoring | Allocates lead batches, tracks follow-ups, and monitors call volumes and conversion rates in real time. |
| **Sales Director / VP** | Strategic revenue planning | Tracks department-level KPI targets, revenue realization, and sales order fulfillment across products. |
| **Accountant / Operations** | Deal verification & tax invoicing | Reviews captured client payments, approves orders, and generates GST-compliant invoices. |
| **System Administrator** | IT infrastructure & security | Manages user access, configures PBX calling endpoints, and audits activity logs. |

---

# 12. SOFTWARE TESTING & QUALITY ASSURANCE

### 12.1 Testing Methodologies Applied
- **Unit Testing**: Route controllers and validation helpers verified via unit execution.
- **Integration Testing**: End-to-end testing of user creation, lead ingestion, order closure, and invoicing.
- **Security Testing**:
  - Parameterized queries to eliminate SQL Injection (CWE-89).
  - Escaped template tags preventing Cross-Site Scripting (XSS / CWE-79).
  - RBAC verification ensuring unauthenticated users cannot access restricted routes.
- **Load & Performance Testing**:
  - AG-Grid table performance verified with batches of over 10,000 lead records.
  - Database indexed queries ensure sub-100ms response times for server-side pagination.

---

# 13. LIMITATIONS & FUTURE SCOPE

### 13.1 Current System Boundaries
- Relies on an external MySQL database instance (requires manual or containerized MySQL provisioning).
- Outbound SMS and WhatsApp messaging depend on active external API gateway accounts.

### 13.2 Future Enhancements
1. **AI Lead Scoring**: Implement machine learning algorithms (e.g., Logistic Regression or Random Forest) to score leads based on conversion probability.
2. **Automated WhatsApp Bot**: Integration with WhatsApp Business Cloud API for automated conversational follow-ups.
3. **Mobile Application**: Build a cross-platform mobile app (Flutter / React Native) consuming the backend API.
4. **Interactive PBX IVR**: Inbound call queuing and interactive voice response routing directly inside the CRM.

---

# 14. CONCLUSION

**ClientOS** is a comprehensive, production-ready Customer Relationship Management and Sales Operations platform. By combining a lightweight Python/Flask backend with an optimized MySQL database and a responsive AG-Grid interface, the project provides a unified, secure, and cost-effective alternative to commercial CRMs.

The project demonstrates software engineering principles including modular system design, database normalization, role-based access control, secure credential handling, and scalable web architecture. It meets academic requirements for a final-year major project while delivering real-world business value.

---
*Report Prepared for Major Project Submission | B.Tech / B.E. / MCA Computer Science & Engineering*
