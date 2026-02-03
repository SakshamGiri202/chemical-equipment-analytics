from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
import json


class Dataset(models.Model):
    file_name = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    total_records = models.IntegerField(validators=[MinValueValidator(0)])
    avg_flowrate = models.FloatField()
    avg_pressure = models.FloatField()
    avg_temperature = models.FloatField()
    equipment_type_distribution = models.JSONField()
    max_flowrate = models.IntegerField()
    min_flowrate = models.IntegerField()
    max_pressure = models.FloatField()
    min_pressure = models.FloatField()
    max_temperature = models.IntegerField()
    min_temperature = models.IntegerField()

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.file_name} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"

    @classmethod
    def keep_latest_datasets(cls, limit=5):
        datasets = cls.objects.all().order_by("-uploaded_at")
        if datasets.count() > limit:
            for dataset in datasets[limit:]:
                dataset.delete()
