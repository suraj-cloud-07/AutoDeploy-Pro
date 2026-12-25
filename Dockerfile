
FROM python:3.14-alpine3.25

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Update Alpine security packages
RUN apk update \
    && apk upgrade --no-cache \
    && rm -rf /var/cache/apk/*

# Install application dependencies and remove build tools
COPY requirements.txt .

RUN python -m pip install --no-cache-dir --upgrade pip setuptools \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip uninstall -y pip setuptools \
    && rm -rf /root/.cache/pip /home/appuser/.cache/pip

# Create non-root application user
RUN adduser -D -H -s /sbin/nologin appuser

COPY app/ ./app/
COPY wsgi.py .

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:8000", "--access-logfile", "-", "--error-logfile", "-", "wsgi:app"]
