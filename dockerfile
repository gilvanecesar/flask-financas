# Usa imagem base do Python
FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Copia tudo pro container
COPY . .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Expõe a porta padrão do Flask
EXPOSE 5000

# Define a variável de ambiente pro Flask rodar
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0

# Comando de execução
CMD ["flask", "run"]
