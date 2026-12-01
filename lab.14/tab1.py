
import unittest


# Функция расчёта скидки
def calculate_discount(price, discount):

    if isinstance(price, bool) or isinstance(discount, bool):
        raise TypeError("Неверный тип данных")

    if not isinstance(price, (int, float)):
        raise TypeError("Цена должна быть числом")

    if not isinstance(discount, (int, float)):
        raise TypeError("Скидка должна быть числом")

    if price < 0:
        raise ValueError("Цена не может быть отрицательной")

    if discount < 0 or discount > 100:
        raise ValueError("Скидка должна быть от 0 до 100")

    result = price * (1 - discount / 100)

    return round(result, 2)


# Класс автоматических тестов
class DiscountTests(unittest.TestCase):

    def test_normal(self):
        self.assertEqual(calculate_discount(100, 10), 90)

    def test_another(self):
        self.assertEqual(calculate_discount(200, 25), 150)

    def test_zero_discount(self):
        self.assertEqual(calculate_discount(100, 0), 100)

    def test_full_discount(self):
        self.assertEqual(calculate_discount(100, 100), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_discount(0, 50), 0)

    def test_rounding(self):
        self.assertEqual(calculate_discount(99.99, 15), 84.99)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, 101)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_discount(-100, 10)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            calculate_discount("100", 10)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, -5)


# Запуск программы и тестов
if __name__ == "__main__":
    print("Расчёт скидки в магазине")
    print("Цена товара: 100")
    print("Скидка: 10%")
    print("Итоговая цена:", calculate_discount(100, 10))

    print("\nРезультаты автоматических тестов:")
    unittest.main()