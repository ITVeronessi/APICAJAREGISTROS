#!/bin/bash
echo "🚀 Iniciando servidor FastAPI..."

# Confirmar ruta actual
echo "📂 Directorio actual: $(pwd)"

# Variables de configuración
APP_PATH="main:app"         # Ruta de la app FastAPI
HOST="0.0.0.0"              # Escucha en todas las interfaces
PORT=${PORT:-8000}          # Render asigna automáticamente un puerto si existe la variable PORT

# Ejecutar el servidor
exec uvicorn $APP_PATH --host $HOST --port $PORT --reload
