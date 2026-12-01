# --- build ---
FROM python:3.13-alpine AS build
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- runtime ---
FROM python:3.13-alpine
RUN apk upgrade --no-cache \
 && python -m pip uninstall -y pip setuptools wheel || true \
 && adduser -D -H -u 10001 appuser
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY --from=build /install /usr/local
COPY app.py .
USER 10001
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:8080/health || exit 1
CMD ["gunicorn", "-b", "0.0.0.0:8080", "-w", "2", "--worker-tmp-dir", "/dev/shm", "app:app"]
