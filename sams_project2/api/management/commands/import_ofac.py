import csv
from django.core.management.base import BaseCommand
from api.models import OFACEntry


class Command(BaseCommand):
    help = 'Import OFAC SDN list from local CSV file'

    def handle(self, *args, **kwargs):
        try:
            with open('sdn.csv', newline='', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                count = 0
                for row in reader:
                    OFACEntry.objects.get_or_create(
                        name=row.get('name', '').strip(),
                        sdn_type=row.get('type', '').strip(),  # matches model field
                        program=row.get('program', '').strip(),
                        nationality=row.get('nationality', '').strip(),
                        remarks=row.get('remarks', '').strip(),
                    )
                    count += 1
                self.stdout.write(self.style.SUCCESS(f"✅ Imported {count} OFAC records."))
        except FileNotFoundError:
            self.stderr.write(self.style.ERROR("❌ sdn.csv file not found in the project root."))
