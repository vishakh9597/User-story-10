def classify_loyalty(total_spent):
    """
    Classify loyalty segment based on spending
    """

    if total_spent >= 10000:
        return "PLATINUM"

    elif total_spent >= 5000:
        return "GOLD"

    elif total_spent >= 1000:
        return "SILVER"

    else:
        return "BRONZE"


def determine_customer_activity(status, total_orders):
    """
    Determine customer activity status
    """

    if status == "INACTIVE":
        return "INACTIVE_CUSTOMER"

    if total_orders == 0:
        return "INACTIVE_CUSTOMER"

    return "ACTIVE_CUSTOMER"