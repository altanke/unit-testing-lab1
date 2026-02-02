def calculate_fare(zones, ticket_type):
    if zones not in [1, 2, 3]:
        raise ValueError("Количество зон может быть только 1, 2 или 3")

    if ticket_type not in ['adult', 'child']:
        raise ValueError("Тип билета должен быть 'adult' или 'child'")

    base_price = zones * 100

    if ticket_type == 'child':
        return base_price * 0.5

    return base_price