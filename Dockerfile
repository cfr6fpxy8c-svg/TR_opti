# Cloud Run job tr-binance-exec (europe-west9): sends the Binance DEMO orders of the optimised portfolio.
# Standard library only, no dependency installed. Built with: gcloud run jobs deploy --source .
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY scanner/ scanner/
COPY config/ config/
RUN mkdir -p data frontend/data && useradd --uid 10001 --no-create-home app && chown -R app /app/data /app/frontend
USER app
ENTRYPOINT ["python", "-m", "scanner.binance_exec_job"]
