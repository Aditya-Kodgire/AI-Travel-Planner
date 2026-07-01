def get_hotels(city):
    return [
        {
            "name": "Hotel Paradise",
            "price_per_night": 2500,
            "rating": 4.5
        },
        {
            "name": "Sea View Resort",
            "price_per_night": 1800,
            "rating": 4.2
        }
    ]

print(get_hotels("Goa"))