# 1. Usamos una imagen oficial de Python ligera
FROM python:3.11-slim

# 2. Creamos una carpeta para la app dentro del contenedor
WORKDIR /app

# 3. Copiamos el archivo de dependencias y las instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiamos el resto del código (app.py y models.py)
COPY . .

# 5. El comando para ejecutar tu script
CMD ["python", "main.py"]