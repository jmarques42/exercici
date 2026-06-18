#!/bin/sh

echo "Aguardando banco de dados..."
sleep 3

echo "Rodando migrations..."
alembic upgrade head

echo "Iniciando API..."
uvicorn dependencies.main:app --host 0.0.0.0 --port 8000
