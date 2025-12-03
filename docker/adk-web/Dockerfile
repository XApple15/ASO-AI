# docker/adk-web/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Set non-root user for better security (optional)
RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

# Install runtime deps (adjust if your project has extra system packages)
# If you need build tools, move installation into a root stage or use --no-install-recommends
USER root
RUN python -m pip install --upgrade pip
USER appuser

# Copy project files (assumes adk-web/ contains main.py, requirements.txt, src/, demo-files/, server.py etc.)
COPY --chown=appuser:appuser ../adk-web/ /app/

# Install Python dependencies if requirements.txt exists
RUN if [ -f /app/requirements.txt ]; then pip install --no-cache-dir -r /app/requirements.txt; fi

ENV ADK_WORKING_DIRECTORY=/app/demo-files
ENV ADK_SERVER_SCRIPT_PATH=/app/server.py
ENV ADK_MODEL=ollama_chat/llama3.2:3b

EXPOSE 3000

# Default command: run your adk main. Adjust if entrypoint is different.
CMD ["python", "main.py"]