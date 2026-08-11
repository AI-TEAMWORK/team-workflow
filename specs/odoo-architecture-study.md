# Comprehensive Architecture Study: Odoo Enterprise Framework

## 1. Executive Summary & Overview
**Odoo** is an open-source, modular Enterprise Resource Planning (ERP) and CRM framework written primarily in **Python** (backend), **PostgreSQL** (database), and **Owl / JS** (Web Client / Frontend).

The codebase structure is split cleanly between:
- **`odoo/` (Framework Core Kernel)**: Defines ORM, HTTP Dispatcher, API decorators, Service Bus, and CLI runner.
- **`addons/` (Functional Business Modules)**: Contains 600+ business applications (Accounting, Sales, CRM, Inventory, Manufacturing, HR, E-commerce, etc.).

---

## 2. Core Kernel Architecture (`odoo/`)

### A. Object-Relational Mapping (ORM) — `odoo/models.py` & `odoo/fields/`
Odoo models inherit from three primary base classes:
1. **`Model` (`BaseModel`)**: Regular persistent database models mapped to PostgreSQL tables.
2. **`TransientModel`**: Temporary tables automatically vacuumed periodically (used for wizards, multi-step dialogs).
3. **`AbstractModel`**: Non-persistent abstract base classes for code reuse/inheritance without table creation.

**Field Types (`odoo/fields.py`):**
- Scalar: `Char`, `Text`, `Integer`, `Float`, `Boolean`, `Date`, `Datetime`, `Binary`, `Selection`.
- Relational: `Many2one`, `One2many`, `Many2many`.
- Computed Fields: `compute='_compute_name'`, `store=True/False`, `depends('field_a')`.

### B. Method API Decorators — `odoo/api.py`
- `@api.model`: Method operates on the model class (no specific recordset).
- `@api.depends('field_a', 'field_b')`: Triggers computed field recalculation.
- `@api.onchange('field_a')`: Executes dynamic UI logic in frontend when field changes.
- `@api.constrains('field_a')`: Python-level database constraints.

### C. HTTP & Web Routing — `odoo/http.py`
- Uses custom WSGI HTTP server & dispatcher built on Werkzeug.
- `@http.route('/url', type='http'|'json', auth='user'|'public'|'none')` handles web requests, JSON-RPC, and RESTful APIs.

---

## 3. Addon & Module Structure (`addons/<module_name>/`)

Every Odoo module follows a strict convention:

```text
addons/my_module/
├── __manifest__.py        # Metadata, dependencies, security, view declarations
├── __init__.py            # Python package entry point
├── models/                # Python ORM models
│   ├── __init__.py
│   └── my_model.py
├── views/                 # XML UI Views (Form, Tree/List, Kanban, Pivot, Graph)
│   └── my_model_views.xml
├── security/              # Access Control List (ir.model.access.csv) & Record Rules
│   └── ir.model.access.csv
├── data/                  # Initial XML/CSV data load
├── static/                # Frontend assets (Owl JS, CSS, Web Client extensions)
│   └── src/
└── controllers/           # HTTP Web Controllers
    └── main.py
```

---

## 4. Key Architectural Patterns for Autonomous Engineering

1. **Inheritance & Extension (`_inherit`)**:
   - Class extension: Adds fields/methods to existing model without altering base code.
   - Prototypical inheritance: Clones models while adding custom logic.

2. **Domain Syntax (Search Filters)**:
   - Prefix Polish Notation tuples used for queries: `[('state', '=', 'sale'), ('amount_total', '>', 1000)]`.

3. **Security Model**:
   - Group Access: Assigned via `ir.model.access.csv` (Read, Write, Create, Delete).
   - Record Rules (`ir.rule`): Row-level filtering based on user domain (e.g. users only see their own company records).

---

## 5. Summary & Applicability for No.0 Paladin
This deep-dive analysis gives our team full capability to design, extend, or build custom Odoo addons or integrate Odoo ORM workflows via RPC/APIs cleanly.
