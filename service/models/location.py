from django.db import models


class Location(models.Model):
    name = models.CharField(unique=True, max_length=200)
    state = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'location'
