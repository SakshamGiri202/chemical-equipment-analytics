from rest_framework import serializers
from .models import Dataset


class DatasetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dataset
        fields = "__all__"


class CSVUploadSerializer(serializers.Serializer):
    csv_file = serializers.FileField()

    def validate_csv_file(self, value):
        if not value.name.endswith(".csv"):
            raise serializers.ValidationError("File must be a CSV file.")
        return value


class SummarySerializer(serializers.ModelSerializer):
    equipment_type_distribution = serializers.JSONField()

    class Meta:
        model = Dataset
        fields = [
            "id",
            "file_name",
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
