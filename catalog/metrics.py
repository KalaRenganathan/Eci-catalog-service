# catalog/metrics.py
from prometheus_client import Counter, Histogram

# Counters (only go up)
product_view_total = Counter("product_view_total", "Product detail views")
product_search_total = Counter("product_search_total", "Product search/list calls")
event_publish_total = Counter("event_publish_total", "Messages published to RabbitMQ")
event_publish_failures_total = Counter("event_publish_failures_total", "Failed RabbitMQ publishes")

# Histogram for HTTP request duration (milliseconds)
http_request_duration_ms = Histogram(
    "http_request_duration_ms",
    "HTTP request duration in ms",
    buckets=[5,10,20,50,100,200,500,1000,2000]
)
