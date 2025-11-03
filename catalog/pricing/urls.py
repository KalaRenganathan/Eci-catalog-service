from django.urls import path
from .views import QuoteView, PromotionsApplyView

urlpatterns = [
    path("catalog/pricing/quote", QuoteView.as_view(), name="pricing-quote"),
    path("promotions/apply", PromotionsApplyView.as_view(), name="promotions-apply"),
]
