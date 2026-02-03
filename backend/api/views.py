import pandas as pd
from django.http import JsonResponse, HttpResponse
from django.core.files.uploadedfile import InMemoryUploadedFile
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from io import BytesIO
import json
import csv
from io import StringIO

from .models import Dataset
from .serializers import DatasetSerializer, CSVUploadSerializer, SummarySerializer


@api_view(["POST"])
@permission_classes([])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response(
            {"error": "Username and password are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(username=username, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": {"username": user.username},
            }
        )
    else:
        return Response(
            {"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def upload_csv(request):
    try:
        serializer = CSVUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        csv_file = serializer.validated_data["csv_file"]

        # Read and validate CSV content
        csv_content = csv_file.read().decode("utf-8")
        csv_reader = csv.DictReader(StringIO(csv_content))

        # Check required columns
        required_columns = [
            "Equipment Name",
            "Type",
            "Flowrate",
            "Pressure",
            "Temperature",
        ]
        if not all(col in csv_reader.fieldnames for col in required_columns):
            return Response(
                {
                    "error": f"CSV must contain all required columns: {', '.join(required_columns)}",
                    "missing_columns": [
                        col
                        for col in required_columns
                        if col not in csv_reader.fieldnames
                    ],
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Process with Pandas
        df = pd.read_csv(StringIO(csv_content))

        # Validate data types
        try:
            df["Flowrate"] = pd.to_numeric(df["Flowrate"], errors="coerce")
            df["Pressure"] = pd.to_numeric(df["Pressure"], errors="coerce")
            df["Temperature"] = pd.to_numeric(df["Temperature"], errors="coerce")
        except Exception as e:
            return Response(
                {"error": f"Data type conversion failed: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Check for invalid data
        if df[["Flowrate", "Pressure", "Temperature"]].isnull().any().any():
            return Response(
                {
                    "error": "Flowrate, Pressure, and Temperature must contain valid numeric values"
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Validate equipment types
        valid_types = [
            "Pump",
            "Compressor",
            "Valve",
            "Reactor",
            "HeatExchanger",
            "Condenser",
        ]
        if not df["Type"].isin(valid_types).all():
            invalid_types = df[~df["Type"].isin(valid_types)]["Type"].unique().tolist()
            return Response(
                {
                    "error": f"Invalid equipment types found: {invalid_types}",
                    "valid_types": valid_types,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Calculate statistics
        total_records = len(df)
        avg_flowrate = float(df["Flowrate"].mean())
        avg_pressure = float(df["Pressure"].mean())
        avg_temperature = float(df["Temperature"].mean())

        equipment_type_distribution = df["Type"].value_counts().to_dict()

        max_flowrate = int(df["Flowrate"].max())
        min_flowrate = int(df["Flowrate"].min())
        max_pressure = float(df["Pressure"].max())
        min_pressure = float(df["Pressure"].min())
        max_temperature = int(df["Temperature"].max())
        min_temperature = int(df["Temperature"].min())

        # Create dataset record
        dataset = Dataset.objects.create(
            file_name=csv_file.name,
            total_records=total_records,
            avg_flowrate=avg_flowrate,
            avg_pressure=avg_pressure,
            avg_temperature=avg_temperature,
            equipment_type_distribution=equipment_type_distribution,
            max_flowrate=max_flowrate,
            min_flowrate=min_flowrate,
            max_pressure=max_pressure,
            min_pressure=min_pressure,
            max_temperature=max_temperature,
            min_temperature=min_temperature,
        )

        # Keep only latest 5 datasets
        Dataset.keep_latest_datasets()

        serializer = DatasetSerializer(dataset)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response(
            {"error": f"Error processing CSV: {str(e)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def summary_latest(request):
    latest_dataset = Dataset.objects.first()
    if not latest_dataset:
        return Response(
            {"error": "No datasets found"}, status=status.HTTP_404_NOT_FOUND
        )

    serializer = SummarySerializer(latest_dataset)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def summary_history(request):
    datasets = Dataset.objects.all()
    serializer = SummarySerializer(datasets, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dataset_detail(request, id):
    try:
        dataset = Dataset.objects.get(id=id)
        serializer = SummarySerializer(dataset)
        return Response(serializer.data)
    except Dataset.DoesNotExist:
        return Response(
            {"error": "Dataset not found"}, status=status.HTTP_404_NOT_FOUND
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def generate_pdf_report(request, id):
    try:
        dataset = Dataset.objects.get(id=id)

        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = (
            f'attachment; filename="{dataset.file_name}_report.pdf"'
        )

        p = canvas.Canvas(response, pagesize=letter)
        width, height = letter

        # Title
        p.setFont("Helvetica-Bold", 16)
        p.drawString(50, height - 50, f"Equipment Analysis Report")

        # Dataset info
        p.setFont("Helvetica", 12)
        p.drawString(50, height - 80, f"Dataset: {dataset.file_name}")
        p.drawString(
            50,
            height - 100,
            f"Upload Date: {dataset.uploaded_at.strftime('%Y-%m-%d %H:%M:%S')}",
        )
        p.drawString(50, height - 120, f"Total Records: {dataset.total_records}")

        # Summary Statistics
        p.setFont("Helvetica-Bold", 14)
        p.drawString(50, height - 160, "Summary Statistics")

        p.setFont("Helvetica", 11)
        stats_y = height - 180
        p.drawString(50, stats_y, f"Average Flowrate: {dataset.avg_flowrate:.2f} L/min")
        p.drawString(
            50, stats_y - 20, f"Average Pressure: {dataset.avg_pressure:.2f} bar"
        )
        p.drawString(
            50, stats_y - 40, f"Average Temperature: {dataset.avg_temperature:.2f} °C"
        )
        p.drawString(
            50,
            stats_y - 60,
            f"Flowrate Range: {dataset.min_flowrate} - {dataset.max_flowrate} L/min",
        )
        p.drawString(
            50,
            stats_y - 80,
            f"Pressure Range: {dataset.min_pressure:.2f} - {dataset.max_pressure:.2f} bar",
        )
        p.drawString(
            50,
            stats_y - 100,
            f"Temperature Range: {dataset.min_temperature} - {dataset.max_temperature} °C",
        )

        # Equipment Type Distribution
        p.setFont("Helvetica-Bold", 14)
        p.drawString(50, stats_y - 140, "Equipment Type Distribution")

        p.setFont("Helvetica", 11)
        equipment_y = stats_y - 160
        y_offset = 0
        for equipment_type, count in dataset.equipment_type_distribution.items():
            p.drawString(50, equipment_y - y_offset, f"{equipment_type}: {count}")
            y_offset += 20

        p.save()
        return response

    except Dataset.DoesNotExist:
        return Response(
            {"error": "Dataset not found"}, status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {"error": f"Error generating PDF: {str(e)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
