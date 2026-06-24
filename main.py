from models import Application, ApplicationStatus
from data import init_farmers, init_products, init_application_queue
from algorithms import (
    find_farmer_by_inn,
    sort_applications_by_risk,
    process_day_queue,
    get_high_risk_farmers
)
from collections import deque
import os


class AgroBankApp:

    def __init__(self):
        self.farmers_db = init_farmers()
        self.products = init_products()
        self.queue = init_application_queue()
        self.approved_applications = []
        self.rejected_applications = []
        self.application_counter = 0

    def print_menu(self):
        """Главное меню"""
        print("=" * 60)
        print("🌾 AGROBANK - Цифровое страхование урожая 🌾")
        print("=" * 60)
        print(f"📊 В очереди заявок: {len(self.queue)}")
        print(f"✅ Одобрено полисов: {len(self.approved_applications)}")
        print(f"❌ Отклонено заявок: {len(self.rejected_applications)}")
        print("-" * 60)
        print("1. 📝 Подать новую заявку")
        print("2. ⚙️  Обработать рабочий день (3 заявки)")
        print("3. 📈 Отчет по рискам (сортировка)")
        print("4. 📋 Показать все заявки")
        print("5. 🚨 Показать фермеров с высоким риском")
        print("6. 🔄 Сбросить симуляцию")
        print("0. 🚪 Выход")
        print("=" * 60)

    def submit_application(self):
        print("\n📝 Подача заявки на страхование")
        print("-" * 40)

        inn = input("Введите ИНН фермера (10 цифр): ").strip()

        farmer = find_farmer_by_inn(inn, self.farmers_db)

        if not farmer:
            print(f"❌ Фермер с ИНН {inn} не найден!")
            print("💡 Зарегистрируйте фермера в системе (добавьте в базу).")
            input("\nНажмите Enter для продолжения...")
            return

        print(f"\n👨‍🌾 Найден фермер: {farmer.get_info()}")
        print(f"📊 Средняя урожайность: {farmer.get_average_yield():.1f} ц/га")

        print("\n📦 Доступные продукты страхования:")
        for i, product in enumerate(self.products, 1):
            price = product.calculate_price(farmer.farm_area)
            print(f"  {i}. {product.name} - {price} руб. ({product.rate_per_ha} руб/га)")

        try:
            choice = int(input("\nВыберите продукт (1-3): ")) - 1
            if choice < 0 or choice >= len(self.products):
                print("❌ Неверный выбор!")
                input("\nНажмите Enter для продолжения...")
                return
        except ValueError:
            print("❌ Введите число!")
            input("\nНажмите Enter для продолжения...")
            return

        product = self.products[choice]

        self.application_counter += 1
        application = Application(self.application_counter, farmer, product)
        self.queue.append(application)

        print(f"\n✅ Заявка #{application.app_id} добавлена в очередь!")
        print(f"📋 Статус: {application.status.value}")
        input("\nНажмите Enter для продолжения...")

    def process_day(self):
        if not self.queue:
            print("\n📭 Очередь пуста! Сначала подайте заявки.")
            input("\nНажмите Enter для продолжения...")
            return

        print(f"\n⚙️  Обработка рабочего дня (обрабатывается {min(3, len(self.queue))} заявок)")
        print("-" * 40)

        processed = process_day_queue(self.queue, 3)

        for app in processed:
            print(app.get_summary())
            if app.is_approved:
                self.approved_applications.append(app)
            else:
                self.rejected_applications.append(app)

        print(f"\n📊 Итого обработано: {len(processed)}")
        print(f"✅ Одобрено: {len([a for a in processed if a.is_approved])}")
        print(f"❌ Отклонено: {len([a for a in processed if not a.is_approved])}")

        input("\nНажмите Enter для продолжения...")

    def show_risk_report(self):
        if not self.approved_applications:
            print("\n📭 Нет одобренных заявок для анализа.")
            input("\nНажмите Enter для продолжения...")
            return

        print("\n📈 Отчет по рискам (от высокого к низкому)")
        print("=" * 60)

        sorted_apps = sort_applications_by_risk(self.approved_applications)

        print(f"{'№':<4} {'Фермер':<20} {'Урожайность':<12} {'Риск':<10} {'Сумма':<10}")
        print("-" * 60)

        for i, app in enumerate(sorted_apps, 1):
            avg_yield = app.farmer.get_average_yield()
            risk = app.farmer.get_risk_level()
            print(f"{i:<4} {app.farmer.name:<20} {avg_yield:<12.1f} {risk:<10} {app.final_price:<10.2f}")

        input("\nНажмите Enter для продолжения...")

    def show_all_applications(self):
        """Показать все заявки"""
        all_apps = self.approved_applications + self.rejected_applications

        if not all_apps:
            print("\n📭 Нет обработанных заявок.")
            input("\nНажмите Enter для продолжения...")
            return

        print("\n📋 Все обработанные заявки")
        print("=" * 60)

        all_apps.sort(key=lambda a: a.app_id)

        for app in all_apps:
            status_icon = "✅" if app.is_approved else "❌"
            print(f"{status_icon} Заявка #{app.app_id}: {app.farmer.name}")
            print(f"   Статус: {app.status.value}")
            if app.is_approved:
                print(f"   Сумма: {app.final_price} руб.")
            else:
                print(f"   Причина: {app.rejection_reason}")
            print("-" * 40)

        input("\nНажмите Enter для продолжения...")

    def show_high_risk_farmers(self):
        high_risk = get_high_risk_farmers(self.farmers_db)

        if not high_risk:
            print("\n✅ Все фермеры имеют низкий или средний уровень риска!")
        else:
            print("\n🚨 Фермеры с высоким риском для банка:")
            print("-" * 40)
            for farmer in high_risk:
                print(f"👨‍🌾 {farmer.name} (ИНН: {farmer.inn})")
                print(f"   Средняя урожайность: {farmer.get_average_yield():.1f} ц/га")
                print(f"   Площадь: {farmer.farm_area} га")
                print("-" * 40)

        input("\nНажмите Enter для продолжения...")

    def reset_simulation(self):
        self.queue = init_application_queue()
        self.approved_applications = []
        self.rejected_applications = []
        self.application_counter = 0
        print("\n🔄 Симуляция сброшена!")
        input("\nНажмите Enter для продолжения...")

    def run(self):
        while True:
            self.print_menu()

            choice = input("\nВыберите действие: ").strip()

            if choice == "1":
                self.submit_application()
            elif choice == "2":
                self.process_day()
            elif choice == "3":
                self.show_risk_report()
            elif choice == "4":
                self.show_all_applications()
            elif choice == "5":
                self.show_high_risk_farmers()
            elif choice == "6":
                self.reset_simulation()
            elif choice == "0":
                print("\n🌾 Спасибо за использование AgroBank!")
                break
            else:
                print("\n❌ Неверный выбор! Попробуйте снова.")
                input("Нажмите Enter для продолжения...")


if __name__ == "__main__":
    app = AgroBankApp()
    app.run()