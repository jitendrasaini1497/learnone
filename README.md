# LearnOne – Online Learning Platform

LearnOne is a Django-based online learning platform designed to support course management and learning activities.

## Features

- User accounts and authentication
- Course management
- Student course enrollment
- Assessments
- Course reviews
- Instructor-related functionality

## Tech Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL
- **API:** Django REST Framework
- **Image Processing:** Pillow
- **PDF Processing:** pypdf
- **Deployment Support:** Gunicorn, WhiteNoise
- **Development Environment:** GitHub Codespaces

## Project Structure

```text
learnone/
├── accounts/
├── assessments/
├── courses/
├── enrollments/
├── reviews/
├── config/
│   └── settings.py
├── templates/
├── manage.py
├── requirements.txt
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

Make sure you have:

- Python 3.12 or compatible version
- Git
- Docker and Docker Compose
- PostgreSQL (provided through Docker Compose)

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd learnone
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / GitHub Codespaces:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Edit `.env` and provide your database password.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

Check the database container:

```bash
docker compose ps
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver 0.0.0.0:8000
```

Open the forwarded port 8000 in GitHub Codespaces.

## Useful Commands

| Command | Description |
|---|---|
| `python manage.py runserver` | Start development server |
| `python manage.py makemigrations` | Create migrations |
| `python manage.py migrate` | Apply migrations |
| `python manage.py showmigrations` | View migration status |
| `python manage.py createsuperuser` | Create admin account |
| `python manage.py check` | Check project configuration |
| `pip freeze > requirements.txt` | Update dependencies |

## Database

LearnOne uses PostgreSQL as its primary database.

PostgreSQL runs in a Docker container using Docker Compose. Database credentials are stored in a local `.env` file and loaded through environment variables.

## Environment Variables

Refer to `.env.example` for the required database configuration.

Never commit your actual `.env` file or database credentials.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test your changes.
5. Commit and push your work.
6. Open a pull request.

## License

Add the appropriate project license here.