FROM python:3.12-slim
WORKDIR /app
ARG SERVICE_DIR=ai
COPY ${SERVICE_DIR}/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ${SERVICE_DIR}/app ./app
USER 1001
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
