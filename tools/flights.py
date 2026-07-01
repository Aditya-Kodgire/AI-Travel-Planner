def get_flights(route):
    return {
        "route": route,
        "cheapest_month": "September",
        "estimated_price": "₹5000 - ₹7000"
    }
if __name__ == "__main__":
    print(get_flights("Goa"))