#!/bin/bash
set -e

# Run database migrations
alembic upgrade head

# Conditionally seed the database (ephemeral environments only)
if [ "$SEED_ON_STARTUP" = "true" ]; then
    python seed.py
fi

# Start the application (exec replaces shell process for proper signal handling)
exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}
