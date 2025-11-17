#!/bin/sh
# wait-for-postgres.sh

set -e

host="$DATABASE_HOST"
port="$DATABASE_PORT"
user="$DATABASE_USER"

until PGPASSWORD=$DATABASE_PASSWORD psql -h "$host" -p "$port" -U "$user" -c '\q'; do
  >&2 echo "Postgres is unavailable - sleeping"
  sleep 1
done

>&2 echo "Postgres is up - executing command"
exec "$@"