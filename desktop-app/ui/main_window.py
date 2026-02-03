from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QFileDialog,
    QMessageBox,
    QHeaderView,
    QFrame,
    QGridLayout,
    QScrollArea,
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import pandas as pd
from services.api_service import APIService


class ChartWidget(QWidget):
    def __init__(self, chart_type, data, title):
        super().__init__()
        self.chart_type = chart_type
        self.data = data
        self.title = title
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.setLayout(layout)
        self.create_chart()

    def create_chart(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        if self.chart_type == "equipment_type":
            types = list(self.data.keys())
            counts = list(self.data.values())
            ax.bar(types, counts)
            ax.set_xlabel("Equipment Type")
            ax.set_ylabel("Count")
            ax.set_title(self.title)
            plt.xticks(rotation=45)

        elif self.chart_type == "parameter_ranges":
            labels = ["Flowrate (L/min)", "Pressure (bar)", "Temperature (°C)"]
            min_values = [
                self.data["min_flowrate"],
                self.data["min_pressure"],
                self.data["min_temperature"],
            ]
            max_values = [
                self.data["max_flowrate"],
                self.data["max_pressure"],
                self.data["max_temperature"],
            ]
            avg_values = [
                self.data["avg_flowrate"],
                self.data["avg_pressure"],
                self.data["avg_temperature"],
            ]

            x = range(len(labels))
            width = 0.25

            ax.bar(
                [i - width for i in x], min_values, width, label="Minimum", alpha=0.8
            )
            ax.bar(x, max_values, width, label="Maximum", alpha=0.8)
            ax.bar(
                [i + width for i in x], avg_values, width, label="Average", alpha=0.8
            )

            ax.set_xlabel("Parameters")
            ax.set_ylabel("Values")
            ax.set_title(self.title)
            ax.set_xticks(x)
            ax.set_xticklabels(labels)
            ax.legend()

        self.figure.tight_layout()
        self.canvas.draw()


class DashboardWidget(QWidget):
    def __init__(self, api_service):
        super().__init__()
        self.api_service = api_service
        self.current_dataset = None
        self.init_ui()
        self.load_latest_data()

    def init_ui(self):
        main_layout = QVBoxLayout()

        header_layout = QHBoxLayout()
        title_label = QLabel("Dashboard")
        title_label.setFont(QFont("Arial", 18, QFont.Bold))
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        upload_btn = QPushButton("Upload CSV")
        upload_btn.clicked.connect(self.upload_csv)
        header_layout.addWidget(upload_btn)

        history_btn = QPushButton("History")
        history_btn.clicked.connect(self.show_history)
        header_layout.addWidget(history_btn)

        main_layout.addLayout(header_layout)

        summary_frame = QFrame()
        summary_frame.setFrameStyle(QFrame.Box)
        summary_layout = QGridLayout()

        self.total_equipment_label = QLabel("No Data")
        self.avg_flowrate_label = QLabel("No Data")
        self.avg_pressure_label = QLabel("No Data")
        self.avg_temperature_label = QLabel("No Data")

        summary_layout.addWidget(QLabel("Total Equipment:"), 0, 0)
        summary_layout.addWidget(self.total_equipment_label, 0, 1)
        summary_layout.addWidget(QLabel("Avg Flowrate:"), 0, 2)
        summary_layout.addWidget(self.avg_flowrate_label, 0, 3)
        summary_layout.addWidget(QLabel("Avg Pressure:"), 1, 0)
        summary_layout.addWidget(self.avg_pressure_label, 1, 1)
        summary_layout.addWidget(QLabel("Avg Temperature:"), 1, 2)
        summary_layout.addWidget(self.avg_temperature_label, 1, 3)

        summary_frame.setLayout(summary_layout)
        main_layout.addWidget(summary_frame)

        charts_layout = QHBoxLayout()

        self.equipment_chart = None
        self.parameter_chart = None

        charts_layout.addStretch()
        main_layout.addLayout(charts_layout)

        self.setLayout(main_layout)

    def load_latest_data(self):
        try:
            data = self.api_service.get_latest_summary()
            self.current_dataset = data
            self.update_dashboard()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load data: {str(e)}")

    def update_dashboard(self):
        if not self.current_dataset:
            return

        self.total_equipment_label.setText(str(self.current_dataset["total_records"]))
        self.avg_flowrate_label.setText(
            f"{self.current_dataset['avg_flowrate']:.2f} L/min"
        )
        self.avg_pressure_label.setText(
            f"{self.current_dataset['avg_pressure']:.2f} bar"
        )
        self.avg_temperature_label.setText(
            f"{self.current_dataset['avg_temperature']:.2f} °C"
        )

        layout = self.layout()

        if self.equipment_chart:
            layout.removeWidget(self.equipment_chart)
            self.equipment_chart.deleteLater()

        if self.parameter_chart:
            layout.removeWidget(self.parameter_chart)
            self.parameter_chart.deleteLater()

        charts_layout = QHBoxLayout()

        self.equipment_chart = ChartWidget(
            "equipment_type",
            self.current_dataset["equipment_type_distribution"],
            "Equipment Distribution by Type",
        )
        charts_layout.addWidget(self.equipment_chart)

        self.parameter_chart = ChartWidget(
            "parameter_ranges", self.current_dataset, "Parameter Ranges and Averages"
        )
        charts_layout.addWidget(self.parameter_chart)

        layout.addLayout(charts_layout)

    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )

        if file_path:
            try:
                result = self.api_service.upload_csv(file_path)
                QMessageBox.information(
                    self, "Success", f"Uploaded {result['file_name']} successfully!"
                )
                self.load_latest_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Upload failed: {str(e)}")

    def show_history(self):
        if self.parent():
            main_window = self.parent()
            if hasattr(main_window, "show_history_page"):
                main_window.show_history_page()


class HistoryWidget(QWidget):
    def __init__(self, api_service):
        super().__init__()
        self.api_service = api_service
        self.init_ui()
        self.load_history()

    def init_ui(self):
        layout = QVBoxLayout()

        header_layout = QHBoxLayout()
        title_label = QLabel("Dataset History")
        title_label.setFont(QFont("Arial", 18, QFont.Bold))
        header_layout.addWidget(title_label)
        header_layout.addStretch()

        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_history)
        header_layout.addWidget(refresh_btn)

        dashboard_btn = QPushButton("Dashboard")
        dashboard_btn.clicked.connect(self.show_dashboard)
        header_layout.addWidget(dashboard_btn)

        layout.addLayout(header_layout)

        self.history_table = QTableWidget()
        self.history_table.setColumnCount(8)
        self.history_table.setHorizontalHeaderLabels(
            [
                "File Name",
                "Upload Date",
                "Total Records",
                "Avg Flowrate",
                "Avg Pressure",
                "Avg Temperature",
                "Equipment Types",
                "Actions",
            ]
        )

        header = self.history_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.ResizeToContents)

        layout.addWidget(self.history_table)

        self.setLayout(layout)

    def load_history(self):
        try:
            history = self.api_service.get_history()
            self.populate_history_table(history)
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load history: {str(e)}")

    def populate_history_table(self, history):
        self.history_table.setRowCount(len(history))

        for row, dataset in enumerate(history):
            self.history_table.setItem(row, 0, QTableWidgetItem(dataset["file_name"]))
            self.history_table.setItem(
                row, 1, QTableWidgetItem(dataset["uploaded_at"][:10])
            )
            self.history_table.setItem(
                row, 2, QTableWidgetItem(str(dataset["total_records"]))
            )
            self.history_table.setItem(
                row, 3, QTableWidgetItem(f"{dataset['avg_flowrate']:.2f}")
            )
            self.history_table.setItem(
                row, 4, QTableWidgetItem(f"{dataset['avg_pressure']:.2f}")
            )
            self.history_table.setItem(
                row, 5, QTableWidgetItem(f"{dataset['avg_temperature']:.2f}")
            )

            equipment_types = ", ".join(
                [f"{k}: {v}" for k, v in dataset["equipment_type_distribution"].items()]
            )
            self.history_table.setItem(row, 6, QTableWidgetItem(equipment_types))

            download_btn = QPushButton("Download PDF")
            download_btn.clicked.connect(
                lambda checked, d=dataset: self.download_pdf(d)
            )
            self.history_table.setCellWidget(row, 7, download_btn)

    def download_pdf(self, dataset):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save PDF Report",
            f"{dataset['file_name']}_report.pdf",
            "PDF Files (*.pdf)",
        )

        if file_path:
            try:
                self.api_service.download_pdf(dataset["id"], file_path)
                QMessageBox.information(
                    self, "Success", f"PDF report saved to {file_path}"
                )
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to download PDF: {str(e)}")

    def show_dashboard(self):
        if self.parent():
            main_window = self.parent()
            if hasattr(main_window, "show_dashboard_page"):
                main_window.show_dashboard_page()


class MainWindow(QMainWindow):
    def __init__(self, api_service, logout_callback):
        super().__init__()
        self.api_service = api_service
        self.logout_callback = logout_callback
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Chemical Equipment Visualizer")
        self.setGeometry(100, 100, 1200, 800)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.stacked_widget = QStackedWidget()

        self.dashboard_widget = DashboardWidget(self.api_service)
        self.dashboard_widget.setParent(self)
        self.stacked_widget.addWidget(self.dashboard_widget)

        self.history_widget = HistoryWidget(self.api_service)
        self.history_widget.setParent(self)
        self.stacked_widget.addWidget(self.history_widget)

        layout = QVBoxLayout()
        layout.addWidget(self.stacked_widget)
        central_widget.setLayout(layout)

        self.show_dashboard_page()

    def show_dashboard_page(self):
        self.stacked_widget.setCurrentWidget(self.dashboard_widget)
        self.setWindowTitle("Chemical Equipment Visualizer - Dashboard")

    def show_history_page(self):
        self.stacked_widget.setCurrentWidget(self.history_widget)
        self.setWindowTitle("Chemical Equipment Visualizer - History")

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Confirm Exit",
            "Do you want to logout and exit?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if reply == QMessageBox.Yes:
            self.logout_callback()
            event.accept()
        else:
            event.ignore()
