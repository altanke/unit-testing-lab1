import unittest
from unittest.mock import AsyncMock
from transport import calculate_fare, CardService

class TestTransportAsync(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.mock_service = AsyncMock(spec=CardService)

    async def test_successful_payment(self):
        self.mock_service.check_status.return_value = 'Active'
        self.mock_service.get_balance.return_value = 1000

        price = await calculate_fare('card_123', 3, 'adult', self.mock_service)

        self.assertEqual(price, 300)
        self.mock_service.check_status.assert_called_with('card_123')
        self.mock_service.get_balance.assert_called_with('card_123')

    async def test_card_blocked(self):
        self.mock_service.check_status.return_value = 'Blocked'

        with self.assertRaisesRegex(ValueError, "Карта заблокирована"):
            await calculate_fare('card_000', 1, 'adult', self.mock_service)
        
        self.mock_service.get_balance.assert_not_called()

    async def test_insufficient_balance_simulation(self):
        self.mock_service.check_status.return_value = 'Active'
        self.mock_service.get_balance.return_value = 50

        with self.assertRaisesRegex(ValueError, "Недостаточно средств на балансе"):
            await calculate_fare('card_low', 1, 'adult', self.mock_service)

    async def test_child_ticket_balance(self):
        self.mock_service.check_status.return_value = 'Active'
        self.mock_service.get_balance.return_value = 60

        price = await calculate_fare('card_child', 1, 'child', self.mock_service)
        
        self.assertEqual(price, 50.0)

if __name__ == '__main__':
    unittest.main()