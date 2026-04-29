import csv
import os
from decimal import Decimal
from django.core.management.base import BaseCommand
from phone_catalog.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV файла'

    def handle(self, *args, **options):
        file_path = 'phones.csv'

        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f"Файл не найден: {file_path}"))
            return

        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                try:

                    phone, created = Phone.objects.update_or_create(
                        id=row['id'],
                        defaults={
                            'name': row['name'],
                            'price': Decimal(row['price']),
                            'image': row['image'],
                            'release_date': row['release_date'],
                            'lte_exists': row['lte_exists'].lower() in ['true', '1', 'yes'],

                        }
                    )
                    self.stdout.write(
                        self.style.SUCCESS(f"{'Создан' if created else 'Обновлён'}: {phone.name}")
                    )
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f"Ошибка при обработке строки {row.get('id')}: {e}")
                    )