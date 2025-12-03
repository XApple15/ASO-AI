# docker/mcp-server/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Create non-root user
RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

# Copy server code into image (build context is docker/mcp-server)
USER root
COPY --chown=appuser:appuser ../mcp-server/ /app/
RUN python -m pip install --upgrade pip
USER appuser
RUN if [ -f /app/requirements.txt ]; then pip install --no-cache-dir -r /app/requirements.txt; fi

ENV HOST=0.0.0.0
ENV PORT=8000
ENV MCP_API_KEY=""

EXPOSE 8000

# Start uvicorn (assumes main:APP or main:app). Adjust if different.
CMD ["uvicorn", "main:APP", "--host", "0.0.0.0", "--port", "8000"]