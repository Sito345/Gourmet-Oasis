# Gourmet Oasis

> **Where Culinary Art Meets Digital Elegance** — A full-stack restaurant web application built with **Python** and **Django**.

**Gourmet Oasis** brings the atmosphere and menu of a modern restaurant straight to the web. Designed for speed, clarity, and effortless administration, it provides customers with an intuitive digital menu and team showcase while giving restaurant managers complete control over content through Django's administrative suite.

---

### Table of Contents

- [Overview](#overview)
- [Core Capabilities](#core-capabilities)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [Local Setup & Installation](#local-setup--installation)
- [Configuration & Admin Access](#configuration--admin-access)
- [Contributing](#contributing)

---

## Overview

Modern restaurants require a reliable digital presence that organizes diverse menus without overwhelming the visitor. **Gourmet Oasis** solves this by structuring dishes into distinct culinary categories (`Burgers`, `Lavash`, `Main Menu`), highlighting kitchen and hospitality personnel (`Xodim`), and handling customer interactions through server-side validated forms.

---

## Core Capabilities

| Module | Technical & Functional Description |
| :--- | :--- |
| **Categorized Menu Engine** | Dynamic database-driven catalog separating signature burgers, traditional lavash, and main courses with structured pricing and descriptions. |
| **Team & Chef Directory** | Dedicated personnel module (`xodim`) showcasing chefs and staff members with role descriptions and portraits. |
| **Server-Side Forms** | Built-in Django form handling (`forms.py`) with CSRF protection for customer inquiries, feedback, and service requests. |
| **Administrative Suite** | Full CRUD (Create, Read, Update, Delete) management via Django Admin for dishes, categories, media assets, and staff records. |
| **Responsive Layout** | Custom semantic HTML5 templates (`template/`) paired with modular CSS3 (`static/style.css`) optimized across desktop and mobile viewports. |

---

## Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.10+, Django |
| **Frontend** | HTML5, CSS3, Django Template Language (DTL) |
| **Database** | SQLite3 (Development) |
| **Media Processing** | Pillow |

---

## Project Architecture

```text
Gourmet-Oasis/
├── app1/                   # Core domain application
│   ├── migrations/         # Database schema version history
│   ├── admin.py            # Admin dashboard model registrations
│   ├── forms.py            # Form definitions and validation rules
│   ├── models.py           # Relational database models (Menu, Staff, Categories)
│   ├── urls.py             # Application-level URL routing
│   ├── utils.py            # Helper utilities and business logic
│   └── views.py            # Request/response controllers
├── media/                  # User and admin uploaded media storage
│   ├── burger_images/      # Burger category assets
│   ├── lavash_images/      # Lavash category assets
│   ├── menu/               # General dish photography
│   └── xodim/              # Staff profile portraits
├── src/                    # Project-level configuration
│   ├── asgi.py             # ASGI entry point
│   ├── settings.py         # Global Django settings and middleware
│   ├── urls.py             # Root URL dispatcher
│   └── wsgi.py             # WSGI entry point
├── static/                 # Static frontend assets
│   └── style.css           # Global stylesheet
├── template/               # HTML templates
├── .gitignore              # Version control exclusion rules
├── manage.py               # Django command-line management utility
└── requirements.txt        # Pinned Python package dependencies
```

---

## Local Setup & Installation

### Prerequisites

* **Python 3.10** or higher
* **pip** (Python package manager)
* **Git**

### Step-by-Step Guide

1. **Clone the repository**
   ```bash
   git clone https://github.com
   cd Gourmet-Oasis
   ```

2. **Initialize and activate a virtual environment**
   * **Windows (Command Prompt / PowerShell):**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

> [!TIP]
> Once the server is running, open `http://127.0.0` in your browser to view the live application.

---

## Configuration & Admin Access

To manage menu items, upload dish photos, or add staff profiles through the built-in admin panel:

1. Create an administrative account:
   ```bash
   python manage.py createsuperuser
   ```
2. Navigate to `http://127.0.0admin/` and sign in with your credentials.

> [!NOTE]
> Make sure `DEBUG = True` is set in `src/settings.py` during local development so Django serves files from the `media/` and `static/` directories automatically.

---

## Contributing

Contributions, bug reports, and feature enhancements are welcome.

1. Fork the repository (`https://github.com`)
2. Create a feature branch (`git checkout -b feature/your-feature-name`)
3. Commit your changes (`git commit -m "feat: add meaningful description"`)
4. Push to your branch (`git push origin feature/your-feature-name`)
5. Open a Pull Request
