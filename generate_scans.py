import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gate_dashboard.settings")
django.setup()

from dashboard.models import ScanLog

statuses = ["VALID", "INVALID"]

now = datetime.now()

for i in range(300):

    random_hours = random.randint(0, 8)
    random_minutes = random.randint(0, 59)

    scan_time = now - timedelta(hours=random_hours, minutes=random_minutes)

    scan = ScanLog.objects.create(
        serial_number=f"TCL{2000+i}",
        status=random.choice(statuses)
    )

    # update waktu setelah insert
    scan.created_at = scan_time
    scan.save(update_fields=["created_at"])

print("300 scans generated!")