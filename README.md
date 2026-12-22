# Dropbox Sign Clone — Webiizy Web Development Internship Assignment

A responsive full-stack web application inspired by [Dropbox Sign](https://sign.dropbox.com/), built with **HTML5, CSS3, Vanilla JavaScript, Python, and Django (SQLite)**.

## Features Implemented

1. **Homepage (`/`)**
   - Sticky header and navigation bar with dropdown menu and responsive mobile drawer
   - Dark ink black-and-white editorial **Hero Section** with blue CTA buttons and custom document-signing illustration
   - **First section below the hero:** Core features grid + trust metrics strip
   - **Second section below the hero:** Team workflows section with interactive Vanilla JS tabs (`Sales`, `HR`, `Operations`, `Legal`) and workflow illustration
   - Fully responsive across desktop, tablet, and mobile

2. **Start a 30-Day Free Trial — Sign-Up Portal (`/signup/`)**
   - Opens as a **separate dedicated page** (not a popup)
   - Clean white two-column layout (stacks vertically on mobile)
   - **Left column:** "Sign up to Dropbox" button, "Sign up with Google" button, "or" separator, Email, First Name, Surname, Marketing email checkbox, Terms & Privacy Policy text, "Agree and sign up" button, and interactive "All login options" toggle
   - **Right column:** Benefits panel listing **5 templates**, **Data validation**, **Signer fields**, **Template links**, and **Unlimited signatures**

3. **Get a Demo — Popup Modal**
   - Opens only when clicking any **"Get a demo"** button
   - Centered white modal over a dark transparent backdrop, scrollable on small screens
   - Closes via the `×` button, clicking outside the modal, or pressing `Escape`
   - Includes heading `"Get a demo"`, description, First Name, Last Name, Work Email, Phone, Country dropdown, Potential Users dropdown, `"How can we help?"` message field, consent/privacy text, and Submit button
   - Connected directly to the Django backend via `fetch()` with CSRF protection and inline validation feedback

4. **Django Backend (`enquiries` app)**
   - SQLite database (`db.sqlite3`) with `DemoEnquiry` model
   - Server-side form validation (`DemoEnquiryForm`) for all fields including email format, phone digits, dropdown choices, and minimum lengths
   - Saves enquiries only after successful validation and displays a success message
   - Django Admin panel (`/admin/`) configured to view, search, filter, edit, and delete enquiries
   - JSON REST endpoint **`GET /api/enquiries/`** returning all submitted enquiries

---

## Project Structure

```text
dropbox/
├── manage.py
├── requirements.txt
├── README.md
├── dropbox_sign_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── enquiries/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── templates/
│   ├── base.html
│   ├── index.html
│   └── signup.html
└── static/
    ├── css/
    │   ├── styles.css
    │   └── signup.css
    ├── js/
    │   ├── main.js
    │   └── signup.js
    └── images/
        ├── hero-signing.jpg
        └── workflow-section.jpg
```

---

## How to Run (Windows VS Code Terminal — PowerShell)

```powershell
# 1. Open the project folder in VS Code and open a PowerShell terminal
cd c:\Users\ASSS\Documents\dropbox

# 2. Create a Python virtual environment
python -m venv venv

# 3. Activate the virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Apply database migrations
python manage.py makemigrations
python manage.py migrate

# 6. (Optional) Create an admin user for /admin/
python manage.py createsuperuser

# 7. Run automated tests
python manage.py test

# 8. Start the development server
python manage.py runserver
```

### Important URLs

| Page / Endpoint | URL |
|---|---|
| Homepage | `http://127.0.0.1:8000/` |
| 30-Day Free Trial Sign-Up Portal | `http://127.0.0.1:8000/signup/` |
| Demo Enquiry Submit Endpoint (`POST`) | `http://127.0.0.1:8000/submit-demo/` |
| Enquiries JSON API (`GET`) | `http://127.0.0.1:8000/api/enquiries/` |
| Django Admin Panel | `http://127.0.0.1:8000/admin/` |

> **Note:** On Windows PowerShell, if script execution is disabled when running `.\venv\Scripts\Activate.ps1`, run:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
> or run Django directly with `.\venv\Scripts\python.exe manage.py runserver`.
