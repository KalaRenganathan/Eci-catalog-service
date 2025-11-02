import time, uuid, logging
log = logging.getLogger("catalog")

class RequestContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:16]
        start = time.perf_counter()
        response = self.get_response(request)
        dur = int((time.perf_counter() - start) * 1000)
        log.info(
            "http_request",
            extra={
                "event": "http.request",
                "request_id": request.request_id,
                "http_method": request.method,
                "http_path": request.path,
                "http_status": getattr(response, "status_code", 0),
                "duration_ms": dur,
            },
        )
        return response
