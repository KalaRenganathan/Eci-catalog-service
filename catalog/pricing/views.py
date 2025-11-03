from datetime import datetime, timezone
from decimal import Decimal
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .money import money
from .serializers import (
    QuoteIn, QuoteOut, QuoteItemOut,
    PromotionsIn, PromotionsOut, DiscountLine
)

# TODO: wire to your real product table / pricing logic
def get_price_for_sku(sku: str) -> Decimal:
    # Example fallback price. Replace with DB lookup:
    #   product = Product.objects.get(sku=sku)
    #   return Decimal(product.price)
    demo_prices = {
        "SKU1": Decimal("19.99"),
        "SKU2": Decimal("7.50"),
        "SKU3": Decimal("120.00"),
    }
    return demo_prices.get(sku, Decimal("9.99"))

class QuoteView(APIView):
    """
    POST /v1/catalog/pricing/quote
    {
      "items":[{"sku":"SKU1","qty":2}],
      "currency":"USD",
      "customer_id":"C123"
    }
    """
    def post(self, request):
        ser = QuoteIn(data=request.data)
        ser.is_valid(raise_exception=True)
        data = ser.validated_data
        currency = data.get("currency", "USD")

        out_items = []
        for it in data["items"]:
            price = money(get_price_for_sku(it["sku"]))
            out_items.append({
                "sku": it["sku"],
                "qty": it["qty"],
                "unit_price_authoritative": f"{price:.2f}",
                "currency": currency,
            })

        out = QuoteOut({
            "items": out_items,
            "currency": currency,
            "as_of": datetime.now(timezone.utc)
        })
        return Response(out.data, status=status.HTTP_200_OK)


class PromotionsApplyView(APIView):
    """
    POST /v1/promotions/apply
    {
      "items":[{"sku":"SKU1","qty":2,"unit_price":"19.99"}],
      "customer_id":"C123",
      "coupon":"SAVE10"
    }
    Returns discount lines only:
    {
      "discounts": [
        {"type":"ITEM","sku":"SKU1","amount":"-2.00","reason":"COUPON_SAVE10"}
      ]
    }
    """
    def post(self, request):
        ser = PromotionsIn(data=request.data)
        ser.is_valid(raise_exception=True)
        data = ser.validated_data

        coupon = (data.get("coupon") or "").upper()
        discounts = []

        # Example rule: 10 off order for coupon SAVE10 (demo)
        if coupon == "SAVE10":
            # For demo, apply a flat -2.00 to the first item
            discounts.append({
                "type": "ITEM",
                "sku": data["items"][0]["sku"] if data["items"] else "",
                "amount": "-2.00",
                "reason": "COUPON_SAVE10"
            })

        out = PromotionsOut({"discounts": discounts})
        return Response(out.data, status=status.HTTP_200_OK)
