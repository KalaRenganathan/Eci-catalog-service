from decimal import Decimal, ROUND_HALF_EVEN

TWO_DP = Decimal("0.01")

def money(x) -> Decimal:
    return Decimal(x).quantize(TWO_DP, rounding=ROUND_HALF_EVEN)
