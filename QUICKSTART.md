# Quick Start Guide

## First Time Setup

### Option 1: Automatic Setup (Windows)
1. Double-click `setup.bat`
2. Wait for dependencies to install
3. Follow the instructions to start the application

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

#### Frontend Setup
```bash
cd frontend
npm install
```

## Running the Application

### Option 1: Automatic Start (Windows)
Double-click `start.bat` - This will open two terminals automatically

### Option 2: Manual Start

#### Terminal 1 - Backend
```bash
cd backend
# Activate virtual environment
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac

# Start server
python app.py
```

#### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

## Access the Application

Open your browser and navigate to: **http://localhost:3000**

## Quick Test with Sample Data

1. Navigate to the `sample_data` folder
2. Upload the three CSV files:
   - `biometric_sample.csv` → Biometric Data
   - `enrollment_sample.csv` → Enrollment Data  
   - `demographic_sample.csv` → Demographic Data
3. Click "Consolidate & Analyze Data"
4. Explore the dashboard!

## Troubleshooting

**Backend Error - Module not found:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend Error - Cannot find module:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Port already in use:**
- Backend: Change port in `backend/app.py` (line with `app.run`)
- Frontend: Change port in `frontend/vite.config.ts`

## System Requirements

- **Python**: 3.8 or higher
- **Node.js**: 16 or higher
- **RAM**: Minimum 4GB (8GB recommended for large datasets)
- **Disk Space**: 500MB for dependencies

## What's Next?

1. ✅ Upload your own datasets (CSV or Excel)
2. ✅ Explore hierarchical navigation
3. ✅ Run ML analysis for insights
4. ✅ Visualize data with charts and maps
5. ✅ Export consolidated data

For detailed documentation, see [README.md](README.md)
