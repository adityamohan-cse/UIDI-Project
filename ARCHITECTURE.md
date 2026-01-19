# System Architecture & Technical Documentation

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                    (React 18 + TypeScript)                      │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌──────────────┐  ┌──────────────────────┐   │
│  │   Upload   │  │  Dashboard   │  │   Visualizations    │   │
│  │   Screen   │  │    Screen    │  │   (Charts + Maps)   │   │
│  └────────────┘  └──────────────┘  └──────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              │ (Axios)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND API LAYER                          │
│                      (Flask + Python)                           │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────────┐    │
│  │              REST API Endpoints                        │    │
│  │  - /upload/<type>   - /consolidate                     │    │
│  │  - /analyze         - /visualization/*                 │    │
│  │  - /export/*        - /data/*                          │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
┌──────────────────────────┐  ┌──────────────────────────┐
│   Data Processor         │  │    ML Analyzer           │
│   (data_processor.py)    │  │    (ml_analyzer.py)      │
├──────────────────────────┤  ├──────────────────────────┤
│ - Load CSV/Excel         │  │ - K-Means Clustering     │
│ - Merge datasets         │  │ - Isolation Forest       │
│ - Classify data          │  │ - Pattern Analysis       │
│ - Apply filters          │  │ - Trend Detection        │
│ - Prepare visualizations │  │ - Recommendations        │
└──────────────────────────┘  └──────────────────────────┘
                    │                   │
                    └─────────┬─────────┘
                              ▼
                    ┌─────────────────┐
                    │   In-Memory     │
                    │   Data Store    │
                    │   (Python Dict) │
                    └─────────────────┘
```

## Component Architecture

### Frontend Layer

```
src/
├── components/
│   ├── Header.tsx               # App header with branding
│   ├── FileUploader.tsx         # Drag-and-drop upload interface
│   ├── Dashboard.tsx            # Main dashboard container
│   ├── HierarchicalNav.tsx      # Date→State→District→Pin navigation
│   ├── Charts.tsx               # Chart.js visualizations
│   ├── MapVisualization.tsx     # Leaflet map component
│   └── MLInsightsPanel.tsx      # AI insights display
├── context/
│   └── AppContext.tsx           # Global state management
├── services/
│   └── api.ts                   # API client with axios
├── App.tsx                      # Root component
└── main.tsx                     # Application entry point
```

### Backend Layer

```
backend/
├── app.py                       # Flask application & routes
├── data_processor.py            # Data processing logic
├── ml_analyzer.py               # ML algorithms
└── uploads/                     # Temporary file storage
```

## Data Flow

### Upload Flow
```
1. User selects file
   ↓
2. FileUploader → FormData
   ↓
3. POST /api/upload/<type>
   ↓
4. Flask saves file
   ↓
5. DataProcessor.load_file()
   ↓
6. Validate columns
   ↓
7. Store in data_store dict
   ↓
8. Return success response
   ↓
9. Update UI state
```

### Consolidation Flow
```
1. User clicks "Consolidate"
   ↓
2. POST /api/consolidate
   ↓
3. Retrieve 3 datasets from data_store
   ↓
4. DataProcessor.consolidate_datasets()
   ├─ Merge on [date, state, district]
   ├─ Handle missing values
   └─ Add derived columns
   ↓
5. DataProcessor.classify_data()
   ├─ Build hierarchical structure
   ├─ Generate metadata
   └─ Create summaries
   ↓
6. Store consolidated data
   ↓
7. Return statistics
   ↓
8. Navigate to Dashboard
```

### ML Analysis Flow
```
1. User clicks "Run ML Analysis"
   ↓
2. POST /api/analyze
   ↓
3. Get consolidated dataset
   ↓
4. MLAnalyzer.analyze()
   ├─ District Clustering
   │  ├─ Aggregate by district
   │  ├─ K-Means (2-5 clusters)
   │  └─ Interpret clusters
   ├─ Anomaly Detection
   │  ├─ Encode categorical vars
   │  ├─ Isolation Forest
   │  └─ Identify outliers
   ├─ Age Pattern Analysis
   │  ├─ Age distribution
   │  └─ State-wise breakdown
   └─ State Trends
      ├─ Aggregate by state
      └─ Rank states
   ↓
5. Generate recommendations
   ↓
6. Return insights JSON
   ↓
7. Display in MLInsightsPanel
```

### Visualization Flow
```
1. User changes filter
   ↓
2. AppContext updates filters
   ↓
3. useEffect triggers in components
   ↓
4. POST /api/visualization/charts + filters
   ↓
5. DataProcessor.prepare_chart_data()
   ├─ Apply filters
   ├─ Aggregate data
   └─ Format for Chart.js
   ↓
6. Return chart data
   ↓
7. Charts component renders
   
Parallel:
   POST /api/visualization/map + filters
   ↓
   DataProcessor.prepare_map_data()
   ↓
   MapVisualization renders markers
```

## Technology Stack Details

### Backend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.8+ | Core language |
| Flask | 3.0.0 | Web framework |
| Flask-CORS | 4.0.0 | Cross-origin requests |
| Pandas | 2.1.4 | Data processing |
| NumPy | 1.26.2 | Numerical operations |
| Scikit-learn | 1.3.2 | ML algorithms |
| OpenPyXL | 3.1.2 | Excel file handling |

### Frontend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| React | 18.2.0 | UI framework |
| TypeScript | 5.2.2 | Type safety |
| Vite | 5.0.8 | Build tool |
| Chart.js | 4.4.1 | Charts |
| React-Chartjs-2 | 5.2.0 | React wrapper for Chart.js |
| Leaflet | 1.9.4 | Maps |
| React-Leaflet | 4.2.1 | React wrapper for Leaflet |
| Axios | 1.6.2 | HTTP client |
| React-Dropzone | 14.2.3 | File upload |
| Lucide-React | 0.294.0 | Icons |

## API Specification

### Upload Endpoint
```
POST /api/upload/<dataset_type>
Content-Type: multipart/form-data

Parameters:
  - dataset_type: biometric | enrollment | demographic
  - file: File (CSV or Excel)

Response:
{
  "success": true,
  "dataset_type": "biometric",
  "filename": "data.csv",
  "rows": 1000,
  "columns": ["date", "state", "district", ...]
}
```

### Consolidate Endpoint
```
POST /api/consolidate

Response:
{
  "success": true,
  "total_rows": 3000,
  "unique_dates": 10,
  "unique_states": 15,
  "unique_districts": 100
}
```

### ML Analysis Endpoint
```
POST /api/analyze

Response:
{
  "success": true,
  "insights": {
    "district_clustering": { ... },
    "anomaly_detection": { ... },
    "age_group_patterns": { ... },
    "state_trends": { ... },
    "recommendations": [...]
  }
}
```

### Chart Data Endpoint
```
POST /api/visualization/charts
Content-Type: application/json

Body:
{
  "date": "2024-01-15",
  "state": "Maharashtra",
  "district": "",
  "pin_code": "",
  "age_group": ""
}

Response:
{
  "success": true,
  "charts": {
    "age_group_distribution": {
      "labels": ["18-25", "26-35", ...],
      "values": [100, 200, ...]
    },
    ...
  }
}
```

## State Management

### AppContext State
```typescript
interface AppContextType {
  datasetsStatus: DatasetsStatus | null;
  hierarchicalData: HierarchicalData | null;
  mlInsights: MLInsights | null;
  chartData: ChartData | null;
  filters: FilterState;
  loading: boolean;
  error: string | null;
}
```

### Filter State
```typescript
interface FilterState {
  date: string;
  state: string;
  district: string;
  pin_code: string;
  age_group: string;
}
```

## Machine Learning Algorithms

### K-Means Clustering
- **Purpose**: Group similar districts
- **Features**: pin_code count, total records
- **Clusters**: 2-5 (auto-determined)
- **Library**: sklearn.cluster.KMeans
- **Initialization**: k-means++ (10 iterations)

### Isolation Forest
- **Purpose**: Detect anomalies
- **Contamination**: 10% (configurable)
- **Features**: Encoded categorical variables
- **Library**: sklearn.ensemble.IsolationForest
- **Output**: Anomaly labels + top anomalous districts

### Data Preprocessing
- **Scaling**: StandardScaler for numerical features
- **Encoding**: LabelEncoder for categorical variables
- **Handling Missing**: Forward fill + defaults

## Performance Considerations

### Backend Optimizations
- Pandas vectorized operations (100x faster than loops)
- In-memory storage (no database I/O)
- Efficient merge operations (outer join)
- Chunked file reading for large datasets

### Frontend Optimizations
- React.memo for expensive components
- useCallback for stable function references
- Debounced filter updates (300ms)
- Virtual scrolling for large lists
- Code splitting with React.lazy

## Security Features

### Input Validation
- File type checking (CSV, Excel only)
- File size limits (100MB)
- Column name validation
- Date format validation

### Error Handling
- Try-catch blocks around critical operations
- Graceful degradation
- User-friendly error messages
- Automatic cleanup of uploaded files

## Scalability

### Current Limitations
- In-memory storage (RAM dependent)
- Single-threaded processing
- No horizontal scaling
- Session-based (not persistent)

### Production Recommendations
- Add PostgreSQL/MongoDB database
- Implement Redis caching
- Use Celery for async tasks
- Deploy with Gunicorn/uWSGI
- Add load balancer (nginx)
- Docker containerization
- Kubernetes orchestration

## Deployment Architecture (Production)

```
┌─────────────────┐
│   Load Balancer │ (nginx)
│   (SSL/TLS)     │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐  ┌──▼───┐
│Flask │  │Flask │  (Gunicorn workers)
│ App  │  │ App  │
└───┬──┘  └──┬───┘
    │         │
    └────┬────┘
         │
    ┌────▼─────┐
    │  Redis   │  (Caching)
    └────┬─────┘
         │
    ┌────▼─────┐
    │PostgreSQL│  (Persistent storage)
    └──────────┘
```

## Testing Strategy

### Backend Testing
- Unit tests for data_processor.py
- Unit tests for ml_analyzer.py
- Integration tests for API endpoints
- Load testing with large datasets

### Frontend Testing
- Component tests (React Testing Library)
- Integration tests (Cypress)
- E2E user flows
- Cross-browser testing

## Monitoring & Logging

### Backend Logs
```python
import logging
logging.basicConfig(level=logging.INFO)
logger.info(f"Dataset uploaded: {filename}")
```

### Frontend Analytics
- User interaction tracking
- Error boundary for crash reporting
- Performance monitoring (Lighthouse)

---

This architecture is designed for rapid prototyping while maintaining clean separation of concerns and scalability for future enhancements.
