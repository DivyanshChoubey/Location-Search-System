from django.db import models


class SearchLog(models.Model):
    STATUS_CHOICES = [
        ('FOUND', 'Found'),
        ('NOT_FOUND', 'Not Found'),
    ]
    query = models.CharField(max_length=255)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'search_log'
