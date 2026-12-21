# 1. Lightweight Python base image
FROM python:3.14-slim

# 2. Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Application working directory
WORKDIR /app

# 4. Install application dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 5. Create non-root application user
RUN useradd --create-home --shell /usr/sbin/nologin appuser

# 6. Copy application files
COPY app/ ./app/
COPY wsgi.py .

# 7. Set file ownership
RUN chown -R appuser:appuser /app

# 8. Run as non-root user
USER appuser

# 9. Application port
EXPOSE 8000

# 10. Container health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

# 11. Start Gunicorn
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:8000", "--access-logfile", "-", "--error-logfile", "-", "wsgi:app"]
