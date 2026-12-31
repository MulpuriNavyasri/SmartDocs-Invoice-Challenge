
def validate_invoice(details):
    """
    Check invoice calculations and identify issues
    that require human review.
    """

    issues = []
    checks = []

    # 1. Check line-item calculations
    line_items = details.get("line_items") or []

    calculated_subtotal = 0

    for item in line_items:
        quantity = item.get("quantity")
        unit_price = item.get("unit_price")
        amount = item.get("amount")

        if quantity is None or unit_price is None or amount is None:
            issues.append(
                f"Missing calculation details for "
                f"{item.get('description', 'an item')}."
            )
            continue

        expected_amount = quantity * unit_price

        if abs(expected_amount - amount) > 0.01:
            issues.append(
                f"Line-item mismatch for {item.get('description')}: "
                f"expected {expected_amount}, found {amount}."
            )

        calculated_subtotal += amount

    # 2. Check subtotal
    subtotal = details.get("subtotal")

    if subtotal is not None and line_items:
        if abs(calculated_subtotal - subtotal) > 0.01:
            issues.append(
                f"Subtotal mismatch: line items add up to "
                f"{calculated_subtotal}, but invoice shows {subtotal}."
            )
        else:
            checks.append("Line-item amounts match the subtotal.")

    # 3. Check grand total
    tax = details.get("tax")
    grand_total = details.get("grand_total")

    if subtotal is not None and tax is not None and grand_total is not None:
        expected_total = subtotal + tax

        if abs(expected_total - grand_total) > 0.01:
            issues.append(
                f"Grand-total mismatch: expected {expected_total}, "
                f"but invoice shows {grand_total}."
            )
        else:
            checks.append("Subtotal plus tax matches the grand total.")
    else:
        issues.append("Subtotal, tax, or grand total is missing.")

    # 4. Check missing fields
    missing_fields = details.get("missing_fields") or []

    if missing_fields:
        issues.append(
            "AI identified missing or unclear fields: "
            + ", ".join(str(field) for field in missing_fields)
        )

    # 5. Determine review status
    if issues:
        status = "NEEDS HUMAN REVIEW"
    elif not checks:
        status = "INCOMPLETE - HUMAN REVIEW REQUIRED"
    else:
        status = "CHECKS PASSED - PENDING DUPLICATE CHECK"

    return {
        "status": status,
        "checks": checks,
        "issues": issues
    }
