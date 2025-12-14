#!/bin/bash
set -e

# ====================================================
# Script de inicialización para múltiples bases de datos
# PostgreSQL ejecuta automáticamente este script al iniciar
# ====================================================

# ----------------------------------------------------
# 1. Obtener variables de entorno con valores por defecto
# ----------------------------------------------------
ODOO_DB_NAME="${ODOO_DB_NAME:-odoo_db}"
ODOO_DB_USER="${ODOO_DB_USER:-odoo_user}"
ODOO_DB_PASSWORD="${ODOO_DB_PASSWORD:-odoo_password_123}"

BACKEND_DB_NAME="${BACKEND_DB_NAME:-ocr_backend_db}"
BACKEND_DB_USER="${BACKEND_DB_USER:-backend_user}"
BACKEND_DB_PASSWORD="${BACKEND_DB_PASSWORD:-backend_password_123}"

POSTGRES_USER="${POSTGRES_USER:-postgres}"

# ----------------------------------------------------
# 2. Crear usuario Odoo (si no existe)
# ----------------------------------------------------
echo "[1/6] Verificando usuario Odoo: $ODOO_DB_USER"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres <<-EOSQL
    DO \$\$
    BEGIN
        IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = '$ODOO_DB_USER') THEN
            CREATE USER "$ODOO_DB_USER" WITH PASSWORD '$ODOO_DB_PASSWORD';
            RAISE NOTICE 'Usuario Odoo creado: %', '$ODOO_DB_USER';
        ELSE
            RAISE NOTICE 'Usuario Odoo ya existe: %', '$ODOO_DB_USER';
        END IF;
    END
    \$\$;
EOSQL

# ----------------------------------------------------
# 3. Crear usuario Backend (si no existe)
# ----------------------------------------------------
echo "[2/6] Verificando usuario Backend: $BACKEND_DB_USER"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres <<-EOSQL
    DO \$\$
    BEGIN
        IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = '$BACKEND_DB_USER') THEN
            CREATE USER "$BACKEND_DB_USER" WITH PASSWORD '$BACKEND_DB_PASSWORD';
            RAISE NOTICE 'Usuario Backend creado: %', '$BACKEND_DB_USER';
        ELSE
            RAISE NOTICE 'Usuario Backend ya existe: %', '$BACKEND_DB_USER';
        END IF;
    END
    \$\$;
EOSQL

# ----------------------------------------------------
# 4. Crear base de datos Odoo (si no existe)
# ----------------------------------------------------
echo "[3/6] Verificando base de datos Odoo: $ODOO_DB_NAME"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres <<-EOSQL
    SELECT 'CREATE DATABASE "$ODOO_DB_NAME" OWNER "$ODOO_DB_USER"'
    WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = '$ODOO_DB_NAME')\gexec
EOSQL

# ----------------------------------------------------
# 5. Crear base de datos Backend (si no existe)
# ----------------------------------------------------
echo "[4/6] Verificando base de datos Backend: $BACKEND_DB_NAME"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres <<-EOSQL
    SELECT 'CREATE DATABASE "$BACKEND_DB_NAME" OWNER "$BACKEND_DB_USER"'
    WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = '$BACKEND_DB_NAME')\gexec
EOSQL

# ----------------------------------------------------
# 6. Conceder privilegios mínimos necesarios
# ----------------------------------------------------
echo "[5/6] Configurando privilegios en base de datos Backend"
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$BACKEND_DB_NAME" <<-EOSQL
    -- Conceder privilegios básicos al usuario Backend
    GRANT CONNECT ON DATABASE "$BACKEND_DB_NAME" TO "$BACKEND_DB_USER";
    GRANT USAGE ON SCHEMA public TO "$BACKEND_DB_USER";
    GRANT CREATE ON SCHEMA public TO "$BACKEND_DB_USER";
    
    -- Privilegios para tablas futuras
    ALTER DEFAULT PRIVILEGES IN SCHEMA public 
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO "$BACKEND_DB_USER";
    
    -- Privilegios para secuencias futuras
    ALTER DEFAULT PRIVILEGES IN SCHEMA public 
    GRANT USAGE, SELECT ON SEQUENCES TO "$BACKEND_DB_USER";
EOSQL

echo "[6/6] Inicialización completada exitosamente"
echo "============================================="
echo "Bases de datos creadas:"
echo "  - Odoo:      $ODOO_DB_NAME (usuario: $ODOO_DB_USER)"
echo "  - Backend:   $BACKEND_DB_NAME (usuario: $BACKEND_DB_USER)"
echo "============================================="