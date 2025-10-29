FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY api.py app.py start.sh ./
# Make the script executable (on Linux/macOS build hosts)
RUN chmod +x /app/start.sh || true

# Streamlit UI on 8501; API on 5001
EXPOSE 8501 5001
CMD ["/app/start.sh"]
