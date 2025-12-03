# docker/ollama/Dockerfile
FROM ollama/ollama:latest

# Optional build-arg pentru model; dacă nu e setat, nu face pull
ARG OLLAMA_MODEL

# Dacă se dorește descărcarea modelului în build, se poate încerca:
# (nota: depending on base image access, comanda `ollama` trebuie disponibilă în imagine)
RUN if [ -n "$OLLAMA_MODEL" ]; then \
      echo "Pulling Ollama model: $OLLAMA_MODEL"; \
      ollama pull "$OLLAMA_MODEL" || true; \
    fi

EXPOSE 11434

# Servește pe 0.0.0.0 astfel încât celelalte containere să poată accesa serviciul
CMD ["ollama", "serve", "--listen", "0.0.0.0:11434"]