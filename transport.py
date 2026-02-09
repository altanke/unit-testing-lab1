class CardService:
    async def check_status(self, card_id):
        pass 

    async def get_balance(self, card_id):
        pass  

async def calculate_fare(card_id, zones, ticket_type, card_service):
    "Асинхронный расчет стоимости с проверкой карты."
    status = await card_service.check_status(card_id)
    
    if status == 'Blocked':
        raise ValueError("Карта заблокирована")
    if status == 'InsufficientFunds': 
        raise ValueError("Недостаточно средств")
    if status != 'Active':
        raise ValueError("Неизвестный статус карты")

    if zones not in [1, 2, 3]:
        raise ValueError("Количество зон может быть только 1, 2 или 3")
    if ticket_type not in ['adult', 'child']:
        raise ValueError("Тип билета должен быть 'adult' или 'child'")

    base_price = zones * 100
    final_price = base_price
    if ticket_type == 'child':
        final_price *= 0.5

    balance = await card_service.get_balance(card_id)
    if balance < final_price:
        raise ValueError("Недостаточно средств на балансе")

    return final_price