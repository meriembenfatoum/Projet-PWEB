# Sport Shoes Catalog

A full-stack sport shoes catalog app — Vue.js frontend, Flask backend, MySQL database.

## Project Structure

```
meriem-project/
├── backend/
│   ├── app.py            # Flask API
│   ├── requirements.txt  # Python deps
│   └── schema.sql        # MySQL schema
└── frontend/
    └── index.html        # Vue.js SPA
```

## Setup

### 1. Database

Make sure MySQL is running, then:

```bash
mysql -u root -p < backend/schema.sql
```

### 2. Backend

```bash
cd backend

# Create and activate a virtual environment
python3 -m venv
source venv/bin/activate

pip install -r requirements.txt

# Optional: set env vars if your MySQL credentials differ
export DB_USER=root
export DB_PASSWORD=yourpassword
export DB_NAME=shoes_catalog

python app.py
```

The API runs at **http://localhost:5000**.

### 3. Frontend

Simply open `frontend/index.html` in your browser (double-click it, or use any static server).

## API Endpoints

| Me thod | URL | Description |
|--------|-----|-------------|
| `GvenvET`  | `/api/products` | List all products |
| `POST` | `/api/products` | Add a product (JSON body) |
| `GET`  | `/api/products/search?q=text` | Search products by name |

## Features

- **Add product** — form with full front-end + back-end validation
- **View all products** — responsive card grid
- **Live search** — jQuery sends a request on every keystroke; matches at the start are ranked first
