# Chemical Equipment Parameter Visualizer

A comprehensive hybrid web and desktop application for visualizing and analyzing chemical equipment operational data. Built with Django REST Framework backend, React.js web frontend, and PyQt5 desktop application.

## 🏗️ Architecture Overview

```
chemical-equipment-analytics/
├── backend/                    # Django REST API Backend
│   ├── chemical_visualizer/    # Main Django project
│   ├── api/                   # Django API app
│   ├── web-frontend/          # React.js Web App
│   ├── venv/                  # Python virtual environment
│   ├── db.sqlite3             # SQLite database
│   └── requirements.txt       # Python dependencies
├── desktop-app/               # PyQt5 Desktop Application
│   ├── main.py               # Desktop app entry point
│   ├── ui/                   # PyQt5 UI components
│   └── services/             # API service layer
└── README.md                 # This file
```

## 🚀 Features

### Backend (Django + DRF)
- **CSV Processing**: Parse and validate chemical equipment CSV files
- **Data Analytics**: Compute statistics using Pandas
- **PDF Reports**: Generate downloadable PDF reports
- **Authentication**: Token-based authentication with JWT
- **Auto-cleanup**: Keep only latest 5 datasets
- **Admin Panel**: Django admin for data management

### Web Frontend (React.js)
- **Modern UI**: Clean, responsive interface with Tailwind CSS
- **Interactive Charts**: Data visualization with Chart.js
- **Real-time Updates**: Live data refresh after uploads
- **File Upload**: Drag-and-drop CSV upload
- **PDF Download**: One-click report generation

### Desktop App (PyQt5)
- **Native Interface**: Desktop-optimized UI
- **Matplotlib Charts**: Rich visualizations
- **File Management**: Local file dialogs
- **Offline Capability**: Works with API server
- **Cross-platform**: Runs on Windows, macOS, Linux

## 📊 CSV Schema

The application accepts CSV files with the following **exact schema**:

| Column Name | Data Type | Description | Example |
|-------------|-----------|-------------|---------|
| Equipment Name | string | Name/ID of the equipment | "PUMP-001" |
| Type | categorical | Equipment type (6 valid types) | "Pump" |
| Flowrate | integer | Flow rate in L/min | 150 |
| Pressure | float | Pressure in bar | 2.5 |
| Temperature | integer | Temperature in °C | 85 |

**Valid Equipment Types:** Pump, Compressor, Valve, Reactor, HeatExchanger, Condenser

## 🛠️ Environment Setup

### Prerequisites
- Python 3.8+
- Node.js 14+
- pip and npm
- Git

### 1. Clone Repository
```bash
git clone <repository-url>
cd chemical-equipment-analytics
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (for admin access)
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### 3. Web Frontend Setup
```bash
cd backend/web-frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 4. Desktop Application Setup
```bash
# Install system dependencies (Ubuntu/Debian)
sudo apt-get install python3-pyqt5 python3-matplotlib

# Install Python dependencies
pip install PyQt5 matplotlib requests pandas

# Run desktop app
cd desktop-app
python main.py
```

## 📡 API Documentation

### Base URL
```
http://localhost:8000/api
```

### Authentication Endpoints

#### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
    "username": "admin",
    "password": "admin123"
}
```

**Response:**
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "user": {
        "username": "admin"
    }
}
```

### Data Endpoints (All require JWT token)

#### Upload CSV
```http
POST /api/upload-csv/
Authorization: Bearer <access_token>
Content-Type: multipart/form-data

csv_file: <file>
```

**Response:**
```json
{
    "id": 1,
    "file_name": "equipment_data.csv",
    "uploaded_at": "2023-12-01T10:30:00Z",
    "total_records": 25,
    "avg_flowrate": 145.5,
    "avg_pressure": 2.3,
    "avg_temperature": 78.2,
    "equipment_type_distribution": {
        "Pump": 8,
        "Compressor": 5,
        "Valve": 6,
        "Reactor": 3,
        "HeatExchanger": 2,
        "Condenser": 1
    },
    "max_flowrate": 200,
    "min_flowrate": 50,
    "max_pressure": 4.0,
    "min_pressure": 1.0,
    "max_temperature": 120,
    "min_temperature": 25
}
```

#### Get Latest Summary
```http
GET /api/summary/latest/
Authorization: Bearer <access_token>
```

#### Get History
```http
GET /api/summary/history/
Authorization: Bearer <access_token>
```

#### Get Specific Dataset
```http
GET /api/dataset/<id>/
Authorization: Bearer <access_token>
```

#### Download PDF Report
```http
GET /api/report/<id>/pdf/
Authorization: Bearer <access_token>
```

## 🎯 Running the Applications

### Backend Server
```bash
cd backend
source venv/bin/activate
python manage.py runserver
```
The API will be available at `http://localhost:8000`

### Web Application
```bash
cd backend/web-frontend
npm start
```
The web app will be available at `http://localhost:3000`

### Desktop Application
```bash
cd desktop-app
python main.py
```
The desktop app will launch with a login dialog

### Django Admin Panel
Access at `http://localhost:8000/admin/`
- Login with superuser credentials created during setup
- View and manage uploaded datasets

## 📝 Sample CSV Data

Create a file `sample_data.csv` with this format:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
PUMP-001,Pump,150,2.5,85
PUMP-002,Pump,120,2.1,78
COMP-001,Compressor,200,4.0,95
VALVE-001,Valve,80,1.5,45
REACTOR-001,Reactor,180,3.2,120
HEAT-001,HeatExchanger,160,2.8,105
COND-001,Condenser,140,2.3,65
```

## 🔧 Development

### Adding New Features

#### Backend
1. Add models in `api/models.py`
2. Create serializers in `api/serializers.py`
3. Implement views in `api/views.py`
4. Add URLs in `api/urls.py`
5. Run migrations

#### Frontend
1. Add components in `src/components/`
2. Update routing in `src/App.tsx`
3. Add API calls in `src/services/api.ts`

#### Desktop App
1. Modify UI in `ui/` directory
2. Update API service in `services/`
3. Add new charts or widgets as needed

### Database Reset
```bash
cd backend
rm db.sqlite3
python manage.py makemigrations
python manage.py migrate
```

### Testing
```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd backend/web-frontend
npm test
```

## 🐛 Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure backend allows frontend origin
   - Check `CORS_ALLOWED_ORIGINS` in Django settings

2. **Authentication Failures**: Verify JWT tokens
   - Check token expiration
   - Ensure `Authorization: Bearer <token>` header

3. **CSV Upload Errors**: Validate CSV format
   - Check column names match exactly
   - Verify data types and valid equipment types

4. **Database Issues**: Run migrations
   ```bash
   python manage.py migrate
   ```

5. **Frontend Build Issues**: Clear node_modules
   ```bash
   rm -rf node_modules package-lock.json
   npm install
   ```

### Logs and Debugging

- Backend logs: Django console output
- Frontend logs: Browser developer console
- Desktop logs: Console output when running from terminal

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review API documentation
- Examine sample data format
- Verify environment setup steps

---

**Built as an internship evaluation project demonstrating full-stack development capabilities.**