# catalog/views.py
from django.http import HttpResponse, JsonResponse
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer
from catalog.metrics import product_view_total, product_search_total

def ping(request):
    return HttpResponse("catalog service is alive")

def health(request):
    return JsonResponse({"status": "Ok", "service": "catalog"})

class ProductViewSet(viewsets.ModelViewSet):
    # ✅ your model does NOT have 'id'; use product_id
    queryset = Product.objects.all().order_by("product_id")
    serializer_class = ProductSerializer

    # ✅ detail pages use SKU in the path (e.g., /v1/catalog/products/WS72/)
    lookup_field = "product_id"       # <-- use product_id if that’s your PK/unique field
    lookup_value_regex = r"[^/]+"

    def list(self, request, *args, **kwargs):
        product_search_total.inc()     # <-- list/search metric
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        product_view_total.inc()       # <-- detail metric
        return super().retrieve(request, *args, **kwargs)

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # ✅ allow exact filters and ranges (DRF/django-filter style)
    filterset_fields = {
        "sku": ["exact", "iexact", "in"],
        "product_id": ["exact", "in"],
        "category": ["exact", "iexact", "in"],
        "is_active": ["exact"],
        "price": ["exact", "gte", "lte"],
        "created_at": ["gte", "lte"],
        "updated_at": ["gte", "lte"],
    }

    # ✅ free text search
    search_fields   = ["sku", "name", "category"]

    # ✅ valid ordering fields; default to newest updated
    ordering_fields = ["product_id", "price", "created_at", "updated_at", "name"]
    ordering        = ["-updated_at"]

    # ✅ optional: support alias query params without django-filter suffixes
    def get_queryset(self):
        qs = super().get_queryset()
        p = self.request.query_params
        # product_id=121  (alias of pk)
        if p.get("product_id"):
            qs = qs.filter(product_id=p["product_id"])
        # min/max price (friendly)
        if p.get("min_price"):
            qs = qs.filter(price__gte=p["min_price"])
        if p.get("max_price"):
            qs = qs.filter(price__lte=p["max_price"])
        return qs
