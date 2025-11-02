# eci_catalog/middleware.py
import time
from django.utils.deprecation import MiddlewareMixin
from catalog.metrics import http_request_duration_ms

class PrometheusTimingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.__start = time.perf_counter()

    def process_response(self, request, response):
        try:
            dur_ms = (time.perf_counter() - getattr(request, "__start", time.perf_counter())) * 1000.0
            http_request_duration_ms.observe(dur_ms)
        finally:
            return response
