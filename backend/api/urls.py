from django.urls import path
from . import views

urlpatterns = [
    path("auth/login/", views.login_view, name="login"),
    path("upload-csv/", views.upload_csv, name="upload_csv"),
    path("summary/latest/", views.summary_latest, name="summary_latest"),
    path("summary/history/", views.summary_history, name="summary_history"),
    path("dataset/<int:id>/", views.dataset_detail, name="dataset_detail"),
    path("report/<int:id>/pdf/", views.generate_pdf_report, name="generate_pdf_report"),
]
