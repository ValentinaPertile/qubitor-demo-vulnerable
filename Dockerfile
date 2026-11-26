# Falla plantada (Módulo C): el contenedor corre como root.
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ app/

# Inseguro: si alguien escapa del contenedor, lo hace como root.
# Crear un usuario sin privilegios (useradd) y usar USER con ese usuario.
USER root
CMD ["python", "-m", "app.utils"]
