import csv

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as csvfile:

            phone_reader = csv.reader(csvfile, delimiter=';')
            # пропускаем заголовок
            next(phone_reader)

            for line in phone_reader:
                id, name, price, image, release_date, lte_exists, slug = line
                Phone.objects.create(
                    id=id,
                    name=name,
                    price=price,
                    image=image,
                    release_date=release_date,
                    lte_exists=lte_exists.lower() in ['true', '1', 'yes'],
                    slug=slug
                )