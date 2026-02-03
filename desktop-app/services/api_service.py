import requests
import json
from typing import Dict, Any, List, Optional


class APIService:
    def __init__(self, base_url: str = "http://localhost:8000/api"):
        self.base_url = base_url
        self.access_token = None
        self.refresh_token = None
        self.session = requests.Session()

    def set_tokens(self, access_token: str, refresh_token: str):
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.session.headers.update({"Authorization": f"Bearer {access_token}"})

    def clear_tokens(self):
        self.access_token = None
        self.refresh_token = None
        self.session.headers.pop("Authorization", None)

    def login(self, username: str, password: str) -> Dict[str, Any]:
        try:
            response = requests.post(
                f"{self.base_url}/auth/login/",
                json={"username": username, "password": password},
            )
            response.raise_for_status()
            data = response.json()
            self.set_tokens(data["access"], data["refresh"])
            return data
        except requests.exceptions.RequestException as e:
            raise Exception(f"Login failed: {str(e)}")

    def upload_csv(self, file_path: str) -> Dict[str, Any]:
        try:
            with open(file_path, "rb") as f:
                files = {"csv_file": f}
                response = self.session.post(
                    f"{self.base_url}/upload-csv/", files=files
                )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Upload failed: {str(e)}")

    def get_latest_summary(self) -> Dict[str, Any]:
        try:
            response = self.session.get(f"{self.base_url}/summary/latest/")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get latest summary: {str(e)}")

    def get_history(self) -> List[Dict[str, Any]]:
        try:
            response = self.session.get(f"{self.base_url}/summary/history/")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get history: {str(e)}")

    def get_dataset(self, dataset_id: int) -> Dict[str, Any]:
        try:
            response = self.session.get(f"{self.base_url}/dataset/{dataset_id}/")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get dataset: {str(e)}")

    def download_pdf(self, dataset_id: int, save_path: str) -> bool:
        try:
            response = self.session.get(f"{self.base_url}/report/{dataset_id}/pdf/")
            response.raise_for_status()

            with open(save_path, "wb") as f:
                f.write(response.content)
            return True
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to download PDF: {str(e)}")
