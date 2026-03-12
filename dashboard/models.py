from django.db import models


class ScanLog(models.Model):

    serial_number = models.CharField(max_length=100)

    status = models.CharField(
        max_length=10,
        choices=[
            ('VALID', 'VALID'),
            ('INVALID', 'INVALID')
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.serial_number