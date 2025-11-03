from rest_framework import serializers

class QuoteItemIn(serializers.Serializer):
    sku = serializers.CharField()
    qty = serializers.IntegerField(min_value=1)

class QuoteIn(serializers.Serializer):
    items = QuoteItemIn(many=True)
    currency = serializers.CharField(required=False, default="USD")
    customer_id = serializers.CharField(required=False, allow_blank=True)

class QuoteItemOut(serializers.Serializer):
    sku = serializers.CharField()
    qty = serializers.IntegerField()
    unit_price_authoritative = serializers.CharField()  # string 2-dp
    currency = serializers.CharField()

class QuoteOut(serializers.Serializer):
    items = QuoteItemOut(many=True)
    currency = serializers.CharField()
    as_of = serializers.DateTimeField()

class PromotionItemIn(serializers.Serializer):
    sku = serializers.CharField()
    qty = serializers.IntegerField(min_value=1)
    unit_price = serializers.CharField()  # 2-dp string coming from caller

class PromotionsIn(serializers.Serializer):
    items = PromotionItemIn(many=True)
    customer_id = serializers.CharField(required=False, allow_blank=True)
    coupon = serializers.CharField(required=False, allow_blank=True)

class DiscountLine(serializers.Serializer):
    type = serializers.ChoiceField(choices=["ITEM", "ORDER"])
    sku = serializers.CharField(required=False, allow_blank=True)   # for ITEM
    amount = serializers.CharField()  # "-2.00"
    reason = serializers.CharField()

class PromotionsOut(serializers.Serializer):
    discounts = DiscountLine(many=True)
