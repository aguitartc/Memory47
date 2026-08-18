# Memory47

Memory47 is an asset and inventory management system with a Django REST Framework backend and a Vue 3 frontend.

## Prerequisites

- Python 3.12+
- Node.js 18+ & npm
- PostgreSQL 16+

---

## 1. Backend Setup (Django)

1. Navigate to the backend directory:
   ```bash
   cd Projectes/Memory47/backend
   ```

2. Create and activate the Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables in [`Projectes/Memory47/backend/.env`](Projectes/Memory47/backend/.env:1):
   ```env
   DEBUG=True
   SECRET_KEY=django-insecure-memory47-local-dev-key
   ALLOWED_HOSTS=*
   DB_ENGINE=django.db.backends.postgresql
   DB_NAME=memory47_db
   DB_USER=postgres
   DB_PASSWORD=postgres
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. Run database migrations:
   ```bash
   export PYTHONPATH=/workspaces/anagu/Projectes/Memory47
   python manage.py migrate --settings=config.settings.dev
   ```

6. Run the development server:
   ```bash
   export PYTHONPATH=/workspaces/anagu/Projectes/Memory47
   python manage.py runserver --settings=config.settings.dev
   ```
   The backend API will be available at `http://localhost:8000/`.

---

## 2. Frontend Setup (Vue 3)

1. Navigate to the frontend directory:
   ```bash
   cd Projectes/Memory47/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```
   The frontend application will be available at `http://localhost:5173/`.

---

## 3. Test Credentials

The following users are pre-configured in the development database:

### Administrator
- **Username**: `admin`
- **Password**: `AdminMemory47!2026`
- **Permissions**: Full superuser access to all workspaces, inventory, locations, events, and audit logs.

### Standard User
- **Username**: `user`
- **Password**: `UserMemory47!2026`
- **Permissions**: Standard operational access.

---

## 4. Documentation

For further architectural and technical details, refer to:
- [`Projectes/Memory47/docs/01-architecture/overview-principles.md`](Projectes/Memory47/docs/01-architecture/overview-principles.md:1)
- [`Projectes/Memory47/docs/02-backend/api-endpoints.md`](Projectes/Memory47/docs/02-backend/api-endpoints.md:1)
- [`Projectes/Memory47/docs/03-frontend/vue-structure.md`](Projectes/Memory47/docs/03-frontend/vue-structure.md:1)
