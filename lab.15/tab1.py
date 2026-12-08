import json
from pathlib import Path
from decimal import Decimal, InvalidOperation

DATA_FILE = Path(__file__).with_name("budget_data.json")
VALID_TYPES = ("доход", "расход")


def load_operations(file_path=DATA_FILE):
    """Загружает операции из JSON. Если файла нет, возвращает пустой список."""
    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Не удалось прочитать файл данных: {error}")
        return []

    if not isinstance(data, list):
        print("Ошибка: файл должен содержать список операций.")
        return []

    operations = []
    for item in data:
        if not isinstance(item, dict):
            continue
        category = item.get("category")
        amount = item.get("amount")
        operation_type = item.get("type")
        try:
            value = Decimal(str(amount))
        except (InvalidOperation, TypeError, ValueError):
            continue

        if (
            isinstance(category, str)
            and category.strip()
            and value > 0
            and operation_type in VALID_TYPES
        ):
            operations.append({
                "category": category.strip(),
                "amount": str(value),
                "type": operation_type
            })
    return operations


def save_operations(operations, file_path=DATA_FILE):
    """Сохраняет список операций в JSON."""
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(operations, file, ensure_ascii=False, indent=4)


def create_operation(category, amount, operation_type):
    """Проверяет и создаёт одну финансовую операцию."""
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Категория не должна быть пустой.")

    if operation_type not in VALID_TYPES:
        raise ValueError("Тип операции должен быть «доход» или «расход».")

    try:
        value = Decimal(str(amount))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("Сумма должна быть числом.") from None

    if not value.is_finite() or value <= 0:
        raise ValueError("Сумма должна быть положительным числом.")

    return {
        "category": category.strip(),
        "amount": str(value),
        "type": operation_type
    }


def calculate_summary(operations):
    """Возвращает сумму доходов, расходов и итоговый баланс."""
    income = Decimal("0")
    expenses = Decimal("0")

    for operation in operations:
        amount = Decimal(str(operation["amount"]))
        if operation["type"] == "доход":
            income += amount
        elif operation["type"] == "расход":
            expenses += amount

    return {
        "income": income,
        "expenses": expenses,
        "balance": income - expenses
    }


def expenses_by_category(operations):
    """Формирует сводку расходов по категориям."""
    summary = {}
    for operation in operations:
        if operation["type"] == "расход":
            category = operation["category"]
            amount = Decimal(str(operation["amount"]))
            summary[category] = summary.get(category, Decimal("0")) + amount
    return summary


def show_operations(operations):
    """Выводит историю финансовых операций."""
    if not operations:
        print("\nОпераций пока нет.")
        return

    print("\n--- История операций ---")
    for number, operation in enumerate(operations, start=1):
        amount = Decimal(str(operation["amount"]))
        print(
            f"{number}. {operation['type'].capitalize()} | "
            f"{operation['category']} | {amount:.2f}"
        )


def show_summary(operations):
    """Выводит доходы, расходы и баланс."""
    result = calculate_summary(operations)
    print("\n--- Финансовая сводка ---")
    print(f"Доходы:  {result['income']:.2f}")
    print(f"Расходы: {result['expenses']:.2f}")
    print(f"Баланс:  {result['balance']:.2f}")


def show_category_summary(operations):
    """Выводит расходы по категориям."""
    result = expenses_by_category(operations)
    print("\n--- Расходы по категориям ---")
    if not result:
        print("Расходов пока нет.")
        return

    for category, amount in sorted(result.items()):
        print(f"{category}: {amount:.2f}")


def add_operation_interactive(operations):
    """Запрашивает данные у пользователя и добавляет операцию."""
    category = input("Введите категорию: ").strip()
    amount = input("Введите сумму: ").strip()
    operation_type = input("Тип операции (доход/расход): ").strip().lower()

    operation = create_operation(category, amount, operation_type)
    operations.append(operation)
    print("Операция успешно добавлена.")


def main():
    operations = load_operations()
    print("=== Учёт личного бюджета ===")

    while True:
        print(
            "\n1. Добавить доход/расход\n"
            "2. Показать историю операций\n"
            "3. Показать финансовую сводку\n"
            "4. Расходы по категориям\n"
            "5. Сохранить данные\n"
            "0. Выход"
        )
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            try:
                add_operation_interactive(operations)
                save_operations(operations)
            except ValueError as error:
                print(f"Ошибка: {error}")
        elif choice == "2":
            show_operations(operations)
        elif choice == "3":
            show_summary(operations)
        elif choice == "4":
            show_category_summary(operations)
        elif choice == "5":
            try:
                save_operations(operations)
                print("Данные сохранены.")
            except OSError as error:
                print(f"Не удалось сохранить данные: {error}")
        elif choice == "0":
            try:
                save_operations(operations)
                print("Данные сохранены. До свидания!")
            except OSError as error:
                print(f"Не удалось сохранить данные: {error}")
            break
        else:
            print("Неизвестная команда. Выберите пункт от 0 до 5.")


if __name__ == "__main__":
    main()
