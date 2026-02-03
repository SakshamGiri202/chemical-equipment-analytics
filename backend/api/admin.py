from django.contrib import admin
from .models import Dataset


@admin.register(Dataset)
class DatasetAdmin(admin.ModelAdmin):
    list_display = [
        "file_name",
        "uploaded_at",
        "total_records",
        "avg_flowrate",
        "avg_pressure",
        "avg_temperature",
    ]
    list_filter = ["uploaded_at"]
    search_fields = ["file_name"]
    readonly_fields = [
        "uploaded_at",
        "total_records",
        "avg_flowrate",
        "avg_pressure",
        "avg_temperature",
        "equipment_type_distribution",
        "max_flowrate",
        "min_flowrate",
        "max_pressure",
        "min_pressure",
        "max_temperature",
        "min_temperature",
    ]

    fieldsets = (
        (
            "Basic Information",
            {"fields": ("file_name", "uploaded_at", "total_records")},
        ),
        ("Averages", {"fields": ("avg_flowrate", "avg_pressure", "avg_temperature")}),
        (
            "Ranges",
            {
                "fields": (
                    "max_flowrate",
                    "min_flowrate",
                    "max_pressure",
                    "min_pressure",
                    "max_temperature",
                    "min_temperature",
                )
            },
        ),
        ("Distribution", {"fields": ("equipment_type_distribution",)}),
    )
