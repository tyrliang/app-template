# Fullstack Copier Template

A [Copier](https://copier.readthedocs.io) template for generating production-ready fullstack web applications.

**Generated stack:**

| Layer | Technology |
|---|---|
| Frontend | React 19 + Vite + TypeScript + Tailwind CSS v4 + shadcn/ui |
| Backend | Python/FastAPI + SQLAlchemy + Alembic |
| Database | PostgreSQL 15 |
| CI/CD | GitHub Actions (lint, test, build, deploy) |
| Deployment | Railway (optional) |
| Containers | Docker Compose |

## What You Get

Every generated project includes:

- **Auth system** — Setup wizard, login, JWT tokens, role-based access (admin/viewer)
- **User management** — List, deactivate, reactivate, change roles
- **Dashboard shell** — Responsive sidebar layout with editorial-minimal design
- **CI/CD pipeline** — Lint, typecheck, test, build on every PR + production deploy
- **Preview environments** — Ephemeral Railway environments per PR (optional)
- **Docker Compose** — Postgres + FastAPI + nginx, one command to start
- **Sentry integration** — Error tracking (optional)
- **Security defaults** — Rate limiting, CORS, Fernet encryption, bcrypt passwords

## Prerequisites

- [Copier](https://copier.readthedocs.io) 9.0+ (`pip install copier`)
- [Python](https://python.org) 3.11+ (for Copier itself)
- [Docker](https://docker.com) & Docker Compose (to run the generated project)
- [Node.js](https://nodejs.org) 20+ (for frontend development)

## Quick Start

### 1. Generate a New Project

```bash
# Install Copier if you haven't
pip install copier

# Generate from this template
copier copy gh:YOUR_USERNAME/slacker-template my-project

# Or from a local clone
copier copy /path/to/slacker-template my-project
```

Copier will prompt you for:

| Question | Default | Description |
|---|---|---|
| `project_name` | — | Display name (e.g., "My App") |
| `project_slug` | auto-derived | URL-safe identifier (e.g., "my-app") |
| `project_description` | "A fullstack web application" | Short description |
| `author_name` | — | Your name |
| `python_version` | 3.12 | Backend Python version |
| `node_version` | 22 | Frontend Node.js version |
| `backend_port` | 8000 | Backend server port |
| `include_sentry` | true | Include Sentry error tracking? |
| `include_railway` | true | Include Railway deploy configs? |

### 2. Post-Generation Setup

```bash
cd my-project

# Configure environment
cp .env.example .env

# Generate Fernet keys for JWT and encryption
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
# Paste the output into .env for both JWT_SECRET_KEY and FERNET_KEY
```

### 3. Install Frontend Dependencies

The generated frontend needs npm packages and shadcn/ui components installed:

```bash
cd frontend
npm install

# Initialize shadcn/ui (auto-detects config from components.json)
npx shadcn@latest init --defaults

# Install required UI components
npx shadcn@latest add button card input label tooltip select
```

### 4. Start the Stack

```bash
# From the project root
docker compose up --build
```

This starts:
- **db** — PostgreSQL 15 on the internal network
- **backend** — FastAPI + uvicorn on the internal network
- **frontend** — nginx reverse proxy exposed on port 80

Visit `http://localhost/` and complete the setup wizard to create your admin account.

### 5. Local Development (without Docker)

**Backend:**
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Set required env vars
export DATABASE_URL=postgresql+psycopg2://myapp:changeme@localhost:5432/myapp
export JWT_SECRET_KEY=$(python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")
export FERNET_KEY=$(python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")

alembic upgrade head
uvicorn main:app --reload  # http://localhost:8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev  # http://localhost:5173 (proxies /api to backend)
```

## Updating Existing Projects

When this template is improved, you can pull updates into projects generated from it:

```bash
cd my-project
copier update
```

Copier will show a diff of changes and let you accept/reject each one. This is why Copier is superior to GitHub Template Repositories — your generated projects stay in sync with template improvements.

## CI/CD Setup (Railway)

If you selected `include_railway=true`, the generated project includes GitHub Actions workflows for deploying to Railway. See the generated project's `README.md` for the full CI/CD setup guide.

**TL;DR:**
1. Run `./deploy/railway-setup.sh setup` to create the Railway project
2. Add `RAILWAY_API_TOKEN` and `RAILWAY_PROJECT_ID` as GitHub repository secrets
3. Push to `main` — production deploys automatically after CI passes
4. Open PRs — ephemeral preview environments are created automatically

## Template Structure

```
slacker-template/
  copier.yml              # Template configuration and questions
  README.md               # This file (how to use the template)
  AGENTS.md               # AI agent context for the template repo
  template/               # Files that get generated
    .env.example.jinja
    .gitignore
    docker-compose.yml.jinja
    README.md.jinja
    AGENTS.md.jinja
    backend/              # FastAPI application
      main.py.jinja
      database.py.jinja
      models.py
      routers/
      schemas/
      services/
      alembic/
      tests/
      Dockerfile.jinja
      ...
    frontend/             # Vite + React + shadcn/ui
      src/
        pages/
        components/
        contexts/
        hooks/
        lib/
      package.json.jinja
      vite.config.ts.jinja
      ...
    .github/workflows/    # CI/CD pipelines
      ci.yml.jinja
      deploy-production.yml.jinja
      deploy-preview.yml.jinja
      ...
    deploy/               # Setup scripts
      railway-setup.sh.jinja
      branch-protection.sh
```

Files with `.jinja` extension are processed by Copier (variables substituted, conditionals evaluated). The `.jinja` suffix is stripped in the generated output.

## Design System

Generated projects use an **editorial-minimal** aesthetic:

- **Typography**: Literata (serif headings), DM Sans (body), JetBrains Mono (data)
- **Colors**: Single teal accent on warm parchment background (oklch color space)
- **Animations**: Subtle fade-in, fade-in-up, staggered reveals
- **Layout**: Responsive sidebar dashboard shell

All design tokens live in `frontend/src/index.css` and are fully customizable.

## Extending Your Generated Project

After generation, you have a clean starting point. Common next steps:

1. **Add domain models** — Edit `backend/models.py` and create Alembic migrations
2. **Add API routes** — Create new files in `backend/routers/` and `backend/schemas/`
3. **Add pages** — Create components in `frontend/src/pages/` and register routes in `App.tsx`
4. **Add shadcn components** — `npx shadcn@latest add <component>` for any additional UI needs
5. **Customize design** — Edit color tokens in `frontend/src/index.css`

## License

MIT
