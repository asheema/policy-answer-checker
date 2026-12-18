"""Three hand-written examples: supported, unsupported, and in-between."""
from checker import check_claims

REFERENCE = (
    "Customers may return unused items within 30 days of delivery. "
    "A receipt or order confirmation is required for all returns. "
    "Refunds are issued to the original payment method within 5 business days "
    "after the returned item is received. Shipping fees are non-refundable."
)

CASES = {
    "supported": "Customers can return unused items within 30 days of delivery.",
    "unsupported": "Customers can return used items for a full refund at any time.",
    "in_between": "A receipt or order confirmation is required for all returns within 30 days of delivery.",
}

if __name__ == "__main__":
    for name, answer in CASES.items():
        print(f"\\n{name.upper()}")
        for result in check_claims(REFERENCE, answer):
            print(f"- {result.verdict}: {result.claim}")
            print(f"  Evidence: {result.evidence}")
