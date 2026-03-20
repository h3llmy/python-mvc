# Python MVC Product Structure

A complete Python MVC boilerplate using **Flask**, **Jinja2**, **PostgreSQL**, and **Docker**.

## 🚀 Features
- **MVC Architecture**: Clear separation of concerns.
- **Modern UI**: Styled with clean, premium CSS and Inter typography.
- **ORM Integration**: Uses SQLAlchemy for reliable PostgreSQL interaction.
- **Dockerized**: One command to spin up the entire stack.

## 🛠️ Tech Stack
- **Framework**: Flask 3.x
- **Template Engine**: Jinja2
- **Database**: PostgreSQL 15
- **ORM**: Flask-SQLAlchemy
- **Containerization**: Docker & Docker Compose

## 🏃 How to Run

1.  **Clone/Copy the project files.**
2.  **Make sure Docker and Docker Compose are installed.**
3.  **Run the following command:**
    ```bash
    docker compose up --build
    ```
4.  **Access the application:**
    Open [http://localhost:5009](http://localhost:5009) in your browser.

## 📁 Project Structure
```text
app/
├── controllers/          # Business logic & Routes (Controllers)
├── templates/            # Jinja2 Layouts (Views)
├── static/               # Assets (CSS, JS, Images)
├── models/               # Database entities (Models)
└── __init__.py           # App factory
run.py                    # Entry point
Dockerfile                # App container config
docker-compose.yml        # Orchestration (Web + DB)
requirements.txt          # Python dependencies
```

---

## 🐍 Running Locally (Without Docker)

If you prefer to run the application directly on your host machine, follow these steps.

### 1. Prerequisites
- **Python 3.10+** installed.
- **PostgreSQL** installed and running on your machine.
- A database created (e.g., named `mvc_db`).

### 2. Set Up a Virtual Environment
It's recommended to use a virtual environment to keep your dependencies isolated.
```bash
# Create the environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
The app expects a connection string for PostgreSQL. Create a `.env` file in the root directory (or set them in your shell):
```text
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/mvc_db
FLASK_ENV=development
FLASK_APP=run.py
```

### 5. Start the Application
```bash
python run.py
```
The app will be available at [http://localhost:5009](http://localhost:5009).

---