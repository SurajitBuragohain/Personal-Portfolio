# Personal Portfolio Website

A responsive Django portfolio website with Home, About, Projects, and Contact pages. Contact form submissions are saved to a MySQL-backed Django model.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a MySQL database, for example:

```sql
CREATE DATABASE portfolio_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

4. Copy `.env.example` to `.env` and update the MySQL credentials.
5. Run migrations:

```powershell
python manage.py migrate
```

6. Start the server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.
