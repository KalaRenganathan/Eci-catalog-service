# services/Eci-catalog-service/catalog/logging_filters.py
import os

SERVICE_NAME = os.getenv("SERVICE_NAME", "catalog")
ENV_NAME = os.getenv("ENV", "local")

def inject_service_env(record):
    """Attach service/env to every log record."""
    if not hasattr(record, "service"):
        record.service = SERVICE_NAME
    if not hasattr(record, "env"):
        record.env = ENV_NAME
    return True
