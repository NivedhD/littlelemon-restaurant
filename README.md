# 🍋 Little Lemon Restaurant

A full-stack restaurant web application built with Django and MySQL. Features a dynamic menu, online table booking system with smart time slot management, and a real-time reservations dashboard.

---

## 📸 Screenshots

| Home                          | About                           |
| ----------------------------- | ------------------------------- |
| ![Home](screenshots/home.png) | ![About](screenshots/about.png) |

| Menu                          | Menu Item                               |
| ----------------------------- | --------------------------------------- |
| ![Menu](screenshots/menu.png) | ![Menu Item](screenshots/menu_item.png) |

| Book a Table                  | Reservations                                  |
| ----------------------------- | --------------------------------------------- |
| ![Book](screenshots/book.png) | ![Reservations](screenshots/reservations.png) |

---

## ✨ Features

- **Dynamic Menu** — Menu items managed through Django admin, displayed as responsive cards with images, descriptions and prices
- **Menu Item Detail** — Click any card to view full item details
- **Smart Table Booking** — Customers book a table with name, guest count, date and time
- **Dynamic Time Slots** — Available times update automatically based on day of week (Mon–Fri, Sat and Sun have different opening hours)
- **Booking Limit** — Maximum 10 bookings per time slot to prevent overbooking
- **Past Date Prevention** — Customers cannot book past dates
- **Reservations Dashboard** — Admin view showing real-time table availability per time slot with progress bars
- **REST API** — Full CRUD API for menu items and bookings with token authentication
- **API Rate Limiting** — Throttling to prevent abuse (10 requests/min for anonymous, 100 for authenticated users)
- **Secure Configuration** — All sensitive values stored in `.env` file, never in code

---

## 🛠️ Tech Stack

| Layer          | Technology                          |
| -------------- | ----------------------------------- |
| Backend        | Python 3, Django 6.0.3              |
| Database       | MySQL 8.0                           |
| REST API       | Django REST Framework               |
| Authentication | Token Auth (djoser)                 |
| Frontend       | HTML5, CSS3, JavaScript (Fetch API) |
| Styling        | Custom CSS — CSS Grid, Flexbox      |
| Fonts          | Google Fonts (Karla, Markazi Text)  |

---

## 📁 Project Structure

```
littlelemon/
├── littlelemon/               # Project configuration
│   ├── settings.py            # All project settings
│   └── urls.py                # Main URL routing
├── restaurant/                # Main app
│   ├── models.py              # Menu and Booking database models
│   ├── views.py               # Page views and API views
│   ├── urls.py                # App URL routing
│   ├── serializers.py         # DRF serializers for API
│   ├── admin.py               # Admin panel registration
│   ├── apps.py                # App configuration
│   └── static/                # Static files
│       ├── css/
│       │   └── style.css      # Main stylesheet
│       └── img/               # Site images
│           ├── menu_items/    # Food images
│           └── logo.png
├── templates/                 # HTML templates
│   ├── base.html              # Master template
│   ├── index.html             # Home page
│   ├── about.html             # About page
│   ├── menu.html              # Menu listing
│   ├── menu_item.html         # Menu item detail
│   ├── book.html              # Booking form
│   ├── reservations.html      # Reservations dashboard
│   └── partials/
│       ├── _header.html       # Shared header and nav
│       └── _footer.html       # Shared footer
├── .env.example               # Environment variable template
├── .gitignore                 # Files excluded from Git
├── requirements.txt           # Python dependencies
└── manage.py                  # Django management tool
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- MySQL 8.0 or higher
- pip

### Installation

**1. Clone the repository:**

```bash
git clone https://github.com/NivedhD/littlelemon.git
cd littlelemon
```

**2. Create and activate a virtual environment:**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

**4. Create a `.env` file** in the project root using `.env.example` as a guide:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=LittleLemon
DB_USER=your-db-user
DB_PASSWORD=your-db-password
DB_HOST=127.0.0.1
DB_PORT=3306
```

**5. Generate a secret key:**

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output and paste it as your `SECRET_KEY` in `.env`.

**6. Create the MySQL database:**

```sql
CREATE DATABASE LittleLemon;
```

**7. Run migrations:**

```bash
python manage.py migrate
```

**8. Create a superuser for admin access:**

```bash
python manage.py createsuperuser
```

**9. Run the development server:**

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

---

## 🔑 Admin Panel

Visit `http://127.0.0.1:8000/admin` and log in with your superuser credentials to:

- Add, edit and delete menu items
- Set the `image_name` field to match a filename in `restaurant/static/img/menu_items/`
- View all bookings

---

## 🌐 Pages

| Page         | URL              | Description                        |
| ------------ | ---------------- | ---------------------------------- |
| Home         | `/`              | Hero banner and restaurant info    |
| About        | `/about/`        | Restaurant story and owners        |
| Menu         | `/menu/`         | All menu items as cards            |
| Menu Item    | `/menu/<id>`     | Single item detail                 |
| Book         | `/book/`         | Table reservation form             |
| Reservations | `/reservations/` | Admin table availability dashboard |

---

## 🔌 API Endpoints

| Method | Endpoint                     | Description             | Auth      |
| ------ | ---------------------------- | ----------------------- | --------- |
| GET    | `/api/menu/`                 | List all menu items     | ✅ Token  |
| POST   | `/api/menu/`                 | Create menu item        | ✅ Token  |
| GET    | `/api/menu/<id>`             | Get single menu item    | ❌ Public |
| PUT    | `/api/menu/<id>`             | Update menu item        | ❌ Public |
| DELETE | `/api/menu/<id>`             | Delete menu item        | ❌ Public |
| GET    | `/booking/tables/`           | List all bookings       | ✅ Token  |
| POST   | `/booking/tables/`           | Create booking          | ✅ Token  |
| GET    | `/bookings-api/`             | Bookings by date (JSON) | ❌ Public |
| DELETE | `/bookings-api/cancel/<id>/` | Cancel a booking        | ❌ Public |
| POST   | `/api-token-auth/`           | Get auth token          | ❌ Public |
| POST   | `/auth/token/login/`         | Login via djoser        | ❌ Public |

### Getting an API Token

```bash
curl -X POST http://127.0.0.1:8000/api-token-auth/ \
  -d "username=your_username&password=your_password"
```

---

## 📄 Environment Variables

| Variable      | Description         | Default         |
| ------------- | ------------------- | --------------- |
| `SECRET_KEY`  | Django secret key   | None — required |
| `DEBUG`       | Debug mode          | `False`         |
| `DB_NAME`     | MySQL database name | None — required |
| `DB_USER`     | MySQL username      | None — required |
| `DB_PASSWORD` | MySQL password      | None — required |
| `DB_HOST`     | MySQL host          | `127.0.0.1`     |
| `DB_PORT`     | MySQL port          | `3306`          |

---

## 🔒 Security Notes

- All sensitive values (`SECRET_KEY`, database credentials) are stored in `.env` which is excluded from version control via `.gitignore`
- CSRF protection is enabled on all POST requests
- API endpoints use token authentication
- API rate limiting prevents abuse
- `DEBUG` is set to `False` by default for safety

---

## 👤 Author

Made by [Nivedh Dinesh](https://github.com/NivedhD)
