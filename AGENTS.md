# AGENTS.md — Fullstack Copier Template

Copier template for generating production-ready fullstack web applications. Generates a monorepo with FastAPI backend, Vite/React/TypeScript frontend, PostgreSQL, Docker Compose, GitHub Actions CI/CD, and optional Railway deployment.

## Template Repository Structure

```
slacker-template/
  copier.yml              # Copier configuration: questions, defaults, post-gen message
  README.md               # How to use this template (end-user docs)
  AGENTS.md               # This file (AI agent context for the template repo itself)
  template/               # _subdirectory — files that get generated into new projects
    .env.example.jinja
    .gitignore
    docker-compose.yml.jinja
    README.md.jinja         # Generated project's README
    AGENTS.md.jinja         # Generated project's AGENTS.md
    backend/                # FastAPI application template
    frontend/               # Vite + React template
    .github/workflows/      # CI/CD pipeline templates
    deploy/                 # Deployment scripts
```

## How Copier Templating Works

### File Processing

- Files ending in `.jinja` are processed by Copier's Jinja2 engine → variables substituted, conditionals evaluated, `.jinja` suffix stripped in output
- Files WITHOUT `.jinja` are copied verbatim
- The `_subdirectory: template` directive in copier.yml means only `template/` contents are generated

### Template Variables (defined in copier.yml)

| Variable | Type | Default | Used In |
|---|---|---|---|
| `project_name` | str | — | Display name, page titles, branding |
| `project_slug` | str | auto-derived | Docker, Railway, DB names, package names |
| `project_description` | str | "A fullstack web application" | README, metadata |
| `author_name` | str | — | README |
| `python_version` | str | "3.12" | Dockerfile, pyproject.toml, CI |
| `node_version` | int | 22 | CI workflow |
| `backend_port` | int | 8000 | Docker, Vite proxy, .env, CI |
| `include_sentry` | bool | true | requirements.txt, main.py |
| `include_railway` | bool | true | Deploy workflows, railway.toml, scripts |

### Derived Variables (computed in Jinja2 expressions)

```
db_name:         {{ project_slug | replace('-', '_') }}
db_user:         {{ project_slug | replace('-', '_') }}
docker_network:  {{ project_slug }}_net
```

### GitHub Actions Escaping

GitHub Actions `${{ expression }}` syntax conflicts with Jinja2 `{{ }}`. All GH Actions expressions in workflow `.jinja` files are wrapped in `{% raw %}...{% endraw %}` blocks.

## Generated Project Architecture

```
my-project/
  docker-compose.yml          # db (Postgres 15), backend (FastAPI), frontend (nginx)
  .env.example                # Environment template
  .github/workflows/          # CI/CD (ci, deploy-production, deploy-preview, cleanup)
  deploy/                     # Railway setup + branch protection scripts
  backend/                    # Python 3.12 — FastAPI + SQLAlchemy + Alembic
    VERSION                   # Backend semver (read at startup, exposed via GET /api/version)
    main.py                   # App entry, lifespan, router registration
    database.py               # Engine, SessionLocal, Base
    models.py                 # SQLAlchemy ORM models (AppUser, Setting)
    routers/                  # API route handlers (auth, users)
    schemas/                  # Pydantic request/response models
    services/                 # Business logic (auth, crypto)
    rate_limit.py             # slowapi Limiter instance
    alembic/                  # Migration config (user generates initial migration)
    tests/                    # pytest test suite
  frontend/                   # React 19 + Vite + Tailwind CSS v4 + shadcn/ui
    VERSION                   # Frontend semver
    src/
      components/layout/      # DashboardShell, ProtectedRoute, ErrorBoundary
      contexts/               # AuthContext
      lib/                    # apiClient (axios), utils, types
      hooks/                  # usePageTitle, use-mobile
      pages/                  # Login, SetupWizard, Dashboard, Settings
    nginx.conf                # Production SPA serve + /api/ proxy
```

## Build & Test Commands (for the TEMPLATE repo)

### Validate Template Syntax

```bash
# Dry-run generation to check for Jinja2 errors
copier copy . /tmp/test-output --defaults --data project_name="Test App"
```

### Test Generated Output

```bash
cd /tmp/test-output
cp .env.example .env
# Fill in JWT_SECRET_KEY and FERNET_KEY
docker compose up --build
```

### Update Template

When modifying the template:

1. Edit files in `template/` directory
2. Test with dry-run generation
3. Verify generated output builds and runs
4. Update copier.yml if adding new questions

## Conventions

### Jinja2 in Template Files

- Use `{{ variable }}` for simple substitutions
- Use `{% if condition %}...{% endif %}` for conditional blocks
- Use `{% raw %}...{% endraw %}` around GitHub Actions expressions
- Use `{{ project_slug | replace('-', '_') }}` for derived values (don't create extra variables)

### File Naming

- `.jinja` suffix on files that need Jinja2 processing
- No `.jinja` suffix on files that are copied verbatim
- Template preserves original file naming conventions (PascalCase for components, snake_case for Python)

### What's Generic vs Domain-Specific

The template includes ONLY generic infrastructure:
- Auth system (JWT, setup wizard, login, roles)
- User management (CRUD)
- Dashboard shell (layout, navigation)
- All infrastructure (Docker, CI/CD, deployment)

Domain-specific features (like Slack integration, analytics, heatmaps from the original slacker project) are intentionally excluded. Users add their own domain logic after generation.
