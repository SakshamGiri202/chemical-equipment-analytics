# API Examples

This document contains example API requests and responses for the Chemical Equipment Parameter Visualizer.

## Base URL
```
http://localhost:8000/api
```

## Authentication

### 1. Login Request

**Endpoint:** `POST /api/auth/login/`

**Request:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

**Response (200 OK):**
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzAxMjM0NTY3LCJpYXQiOjE3MDEyMzA5NjcsImp0aSI6IjJkM2RmNzBjLTQ5ZjYtNGU4MS05YjczLTQyNzRlN2U2ZmM2NyIsInVzZXJfaWQiOjF9.HpqH6tq2v9sLj6GfJH9wXn2R1eG3m7y4F8pL9kE",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiZWZyZXNoIiwiZXhwIjoxNzAxMzE3MzY3LCJpYXQiOjE3MDEyMzA5NjcsImp0aSI6ImY1M2JkM2M0LTU4ZDktNGE4OC05MGJlLTQ4ZTQzNzg4ZmE2NyIsInVzZXJfaWQiOjF9.QW3yL4zP8n9kL7fJ6h5m2p8qR3jK9b5xL1mJ9nWk",
    "user": {
        "username": "admin"
    }
}
```

**Error Response (401 Unauthorized):**
```json
{
    "error": "Invalid credentials"
}
```

## Data Operations

### 2. Upload CSV

**Endpoint:** `POST /api/upload-csv/`

**Request:**
```bash
curl -X POST http://localhost:8000/api/upload-csv/ \
  -H "Authorization: Bearer <access_token>" \
  -F "csv_file=@sample_data.csv"
```

**Response (201 Created):**
```json
{
    "id": 1,
    "file_name": "sample_data.csv",
    "uploaded_at": "2023-12-01T10:30:00Z",
    "total_records": 27,
    "avg_flowrate": 144.44,
    "avg_pressure": 2.61,
    "avg_temperature": 82.04,
    "equipment_type_distribution": {
        "Pump": 6,
        "Compressor": 5,
        "Valve": 6,
        "Reactor": 3,
        "HeatExchanger": 3,
        "Condenser": 4
    },
    "max_flowrate": 220,
    "min_flowrate": 65,
    "max_pressure": 4.2,
    "min_pressure": 1.3,
    "max_temperature": 120,
    "min_temperature": 42
}
```

**Error Response (400 Bad Request - Invalid CSV):**
```json
{
    "error": "CSV must contain all required columns: Equipment Name, Type, Flowrate, Pressure, Temperature",
    "missing_columns": ["Temperature"]
}
```

### 3. Get Latest Summary

**Endpoint:** `GET /api/summary/latest/`

**Request:**
```bash
curl -X GET http://localhost:8000/api/summary/latest/ \
  -H "Authorization: Bearer <access_token>"
```

**Response (200 OK):**
```json
{
    "id": 1,
    "file_name": "sample_data.csv",
    "uploaded_at": "2023-12-01T10:30:00Z",
    "total_records": 27,
    "avg_flowrate": 144.44,
    "avg_pressure": 2.61,
    "avg_temperature": 82.04,
    "equipment_type_distribution": {
        "Pump": 6,
        "Compressor": 5,
        "Valve": 6,
        "Reactor": 3,
        "HeatExchanger": 3,
        "Condenser": 4
    },
    "max_flowrate": 220,
    "min_flowrate": 65,
    "max_pressure": 4.2,
    "min_pressure": 1.3,
    "max_temperature": 120,
    "min_temperature": 42
}
```

### 4. Get History

**Endpoint:** `GET /api/summary/history/`

**Request:**
```bash
curl -X GET http://localhost:8000/api/summary/history/ \
  -H "Authorization: Bearer <access_token>"
```

**Response (200 OK):**
```json
[
    {
        "id": 2,
        "file_name": "equipment_batch_2.csv",
        "uploaded_at": "2023-12-01T11:45:00Z",
        "total_records": 35,
        "avg_flowrate": 152.3,
        "avg_pressure": 2.8,
        "avg_temperature": 85.6,
        "equipment_type_distribution": {
            "Pump": 8,
            "Compressor": 6,
            "Valve": 7,
            "Reactor": 5,
            "HeatExchanger": 5,
            "Condenser": 4
        },
        "max_flowrate": 250,
        "min_flowrate": 70,
        "max_pressure": 4.5,
        "min_pressure": 1.5,
        "max_temperature": 125,
        "min_temperature": 45
    },
    {
        "id": 1,
        "file_name": "sample_data.csv",
        "uploaded_at": "2023-12-01T10:30:00Z",
        "total_records": 27,
        "avg_flowrate": 144.44,
        "avg_pressure": 2.61,
        "avg_temperature": 82.04,
        "equipment_type_distribution": {
            "Pump": 6,
            "Compressor": 5,
            "Valve": 6,
            "Reactor": 3,
            "HeatExchanger": 3,
            "Condenser": 4
        },
        "max_flowrate": 220,
        "min_flowrate": 65,
        "max_pressure": 4.2,
        "min_pressure": 1.3,
        "max_temperature": 120,
        "min_temperature": 42
    }
]
```

### 5. Get Specific Dataset

**Endpoint:** `GET /api/dataset/<id>/`

**Request:**
```bash
curl -X GET http://localhost:8000/api/dataset/1/ \
  -H "Authorization: Bearer <access_token>"
```

**Response (200 OK):**
```json
{
    "id": 1,
    "file_name": "sample_data.csv",
    "uploaded_at": "2023-12-01T10:30:00Z",
    "total_records": 27,
    "avg_flowrate": 144.44,
    "avg_pressure": 2.61,
    "avg_temperature": 82.04,
    "equipment_type_distribution": {
        "Pump": 6,
        "Compressor": 5,
        "Valve": 6,
        "Reactor": 3,
        "HeatExchanger": 3,
        "Condenser": 4
    },
    "max_flowrate": 220,
    "min_flowrate": 65,
    "max_pressure": 4.2,
    "min_pressure": 1.3,
    "max_temperature": 120,
    "min_temperature": 42
}
```

### 6. Download PDF Report

**Endpoint:** `GET /api/report/<id>/pdf/`

**Request:**
```bash
curl -X GET http://localhost:8000/api/report/1/pdf/ \
  -H "Authorization: Bearer <access_token>" \
  -o "equipment_report.pdf"
```

**Response (200 OK):**
- Binary PDF data with filename: `sample_data.csv_report.pdf`

## Error Responses

### Authentication Required (401 Unauthorized)
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### Token Expired (401 Unauthorized)
```json
{
    "detail": "Given token not valid for any token type",
    "code": "token_not_valid"
}
```

### Dataset Not Found (404 Not Found)
```json
{
    "error": "Dataset not found"
}
```

### No Data Available (404 Not Found)
```json
{
    "error": "No datasets found"
}
```

### Validation Errors (400 Bad Request)

#### Invalid Equipment Type
```json
{
    "error": "Invalid equipment types found: ['Motor']",
    "valid_types": ["Pump", "Compressor", "Valve", "Reactor", "HeatExchanger", "Condenser"]
}
```

#### Invalid Data Types
```json
{
    "error": "Flowrate, Pressure, and Temperature must contain valid numeric values"
}
```

## Using with Different Clients

### Python (requests)
```python
import requests

# Login
response = requests.post('http://localhost:8000/api/auth/login/', json={
    'username': 'admin',
    'password': 'admin123'
})
token = response.json()['access']

# Upload CSV
with open('sample_data.csv', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/api/upload-csv/',
        headers={'Authorization': f'Bearer {token}'},
        files={'csv_file': f}
    )
print(response.json())
```

### JavaScript (fetch)
```javascript
// Login
const loginResponse = await fetch('http://localhost:8000/api/auth/login/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    username: 'admin',
    password: 'admin123'
  })
});
const { access } = await loginResponse.json();

// Upload CSV
const formData = new FormData();
formData.append('csv_file', csvFileInput.files[0]);

const uploadResponse = await fetch('http://localhost:8000/api/upload-csv/', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${access}`
  },
  body: formData
});
const result = await uploadResponse.json();
console.log(result);
```

### Shell (curl)
```bash
# Get access token first
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}' | \
  jq -r '.access')

# Use token for API calls
curl -X GET http://localhost:8000/api/summary/latest/ \
  -H "Authorization: Bearer $TOKEN"
```

## Rate Limiting and Security

- All data endpoints require valid JWT token
- Tokens expire after 1 hour (access) and 24 hours (refresh)
- Maximum file upload size: 10MB
- Supported file formats: CSV only
- Automatic cleanup: Only latest 5 datasets are stored

## Testing

Use the provided `sample_data.csv` file to test all endpoints:

1. Login with admin/admin123
2. Upload sample_data.csv
3. Get latest summary to verify data processing
4. Download PDF report
5. Check history to see all uploaded datasets