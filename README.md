# Aadhaar Data Analytics Dashboard

A comprehensive full-stack web application for analyzing Aadhaar datasets with AI/ML capabilities, interactive visualizations, and hierarchical data exploration.

## 🚀 Features

- **Multi-Dataset Upload**: Upload and process three distinct datasets (Biometric, Enrollment, Demographic)
- **Data Consolidation**: Automatically merge and classify data by date, state, district, and age group
- **ML Analysis**: 
  - District clustering using K-Means
  - Anomaly detection with Isolation Forest
  - Age group pattern analysis
  - State-wise trend analysis
- **Interactive Visualizations**:
  - Bar charts and pie charts for data distribution
  - Time-series analysis
  - Interactive maps with drill-down capability
- **Hierarchical Navigation**: Explore data from Date → State → District → Pin Code
- **Data Export**: Download consolidated data in Excel or CSV format
- **No Database Required**: All processing done in-memory

## 📋 Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - REST API framework
- **Pandas** - Data processing and analysis
- **Scikit-learn** - Machine learning (K-Means, Isolation Forest)
- **OpenPyXL** - Excel file handling

### Frontend
- **React 18** with TypeScript
- **Vite** - Build tool
- **Chart.js** - Data visualizations
- **Leaflet** - Interactive maps
- **React Dropzone** - File uploads
- **Axios** - API communication

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the backend server:
```bash
python app.py
```

The backend server will start on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will start on `http://localhost:3000`

## 📊 Usage Guide

### 1. Upload Datasets

- Launch the application at `http://localhost:3000`
- Upload three datasets:
  - **Biometric Data**: Contains biometric information
  - **Enrollment Data**: Contains enrollment details
  - **Demographic Data**: Contains demographic information

**Required columns in each dataset:**
- `date` - Date of the record
- `state` - State name
- `district` - District name
- `pin_code` - Pin code (optional)
- `age_group` - Age group category (optional)

### 2. Data Consolidation

- After uploading all three datasets, click **"Consolidate & Analyze Data"**
- The system will merge all datasets based on common fields
- Data will be automatically classified by date, state, district, and age group

### 3. Explore the Dashboard

**Statistics Overview:**
- View total records, states, districts, and pin codes

**ML Analysis:**
- Click "Run ML Analysis" to get AI-powered insights
- View district clusters, anomalies, age patterns, and state trends
- Get actionable recommendations

**Hierarchical Navigation:**
- Select Date → State → District → Pin Code
- Apply age group filters
- Data updates automatically based on selections

**Visualizations:**
- **Charts**: Age distribution, state/district statistics, time-series
- **Interactive Map**: Geographic distribution with hover details

### 4. Export Data

- Click "Export Excel" or "Export CSV" to download consolidated data
- Files include all merged and processed information

## 📁 Project Structure

```
Aadhaar-Analytics/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── data_processor.py      # Data processing logic
│   ├── ml_analyzer.py         # ML analysis module
│   ├── requirements.txt       # Python dependencies
│   ├── uploads/               # Uploaded files (auto-created)
│   └── .gitignore
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── Header.tsx
│   │   │   ├── FileUploader.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   ├── HierarchicalNav.tsx
│   │   │   ├── Charts.tsx
│   │   │   ├── MapVisualization.tsx
│   │   │   └── MLInsightsPanel.tsx
│   │   ├── context/
│   │   │   └── AppContext.tsx # Global state management
│   │   ├── services/
│   │   │   └── api.ts         # API service layer
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   └── index.html
└── README.md
```

## 🔧 API Endpoints

### Upload
- `POST /api/upload/<dataset_type>` - Upload biometric/enrollment/demographic dataset

### Data Operations
- `GET /api/datasets/status` - Get upload status of all datasets
- `POST /api/consolidate` - Consolidate all three datasets
- `POST /api/analyze` - Run ML analysis
- `GET /api/data/hierarchy` - Get hierarchical data structure
- `POST /api/data/filter` - Filter data based on parameters

### Visualizations
- `POST /api/visualization/charts` - Get chart data
- `POST /api/visualization/map` - Get map data

### Export
- `GET /api/export/excel` - Export as Excel file
- `GET /api/export/csv` - Export as CSV file

## 📝 Sample Data Format

### CSV Example:
```csv
date,state,district,pin_code,age_group,additional_field1,additional_field2
2024-01-15,Maharashtra,Mumbai,400001,18-25,value1,value2
2024-01-15,Karnataka,Bangalore,560001,26-35,value3,value4
```

### Excel Format:
- Same structure as CSV
- Can have additional columns specific to each dataset type
- Supports .xlsx and .xls formats

## 🤖 ML Features Explained

### District Clustering
- Groups districts into clusters based on similarity
- Uses features like number of pin codes and total records
- Classifies as urban, semi-urban, or rural areas

### Anomaly Detection
- Identifies unusual patterns in data
- Uses Isolation Forest algorithm
- Highlights districts with anomalous behavior

### Age Group Analysis
- Analyzes distribution of age groups
- Identifies dominant demographics
- Provides state-wise breakdown

### State Trends
- Compares states by total records
- Shows district and pin code coverage
- Ranks states by enrollment numbers

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Drag & Drop Upload**: Easy file upload experience
- **Real-time Updates**: Charts and maps update based on filters
- **Loading States**: Visual feedback during processing
- **Error Handling**: Clear error messages and recovery options

## 🚫 Limitations

- Maximum file size: 100MB per file
- In-memory processing (no persistent storage)
- Map coordinates are approximated (use geocoding service for production)
- Single-user application (no authentication/multi-user support)

## 🔮 Future Enhancements

- Add user authentication
- Implement database storage
- Real geocoding for accurate map markers
- Advanced ML models (prediction, forecasting)
- Real-time data streaming
- Export to additional formats (PDF reports)
- Multi-language support

## 🐛 Troubleshooting

**Backend won't start:**
- Ensure Python 3.8+ is installed
- Check if virtual environment is activated
- Verify all dependencies are installed

**Frontend build errors:**
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`
- Check Node.js version (16+)

**CORS errors:**
- Ensure backend is running on port 5000
- Check frontend proxy configuration in vite.config.ts

**File upload fails:**
- Verify file format (CSV or Excel)
- Check required columns are present
- Ensure file size is under 100MB

## 📄 License

This project is free and open-source. No license restrictions.

## 👨‍💻 Developer

Built with 10+ years of full-stack development experience.

---

**Note**: This is a prototype application. For production use, consider adding:
- Database integration (PostgreSQL, MongoDB)
- Authentication & authorization
- Docker containerization
- Cloud deployment (AWS, Azure, GCP)
- Comprehensive testing
- CI/CD pipeline
