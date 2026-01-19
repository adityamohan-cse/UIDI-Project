# 🚀 Getting Started - Visual Guide

## Step-by-Step Setup & Usage

---

## 📦 Installation (First Time Only)

### Option 1: Automatic Setup (Recommended) ⚡

**Windows Users:**
```
1. Navigate to project folder
2. Double-click: setup.bat
3. Wait for installation to complete
4. Done! ✅
```

### Option 2: Manual Setup 🔧

**Step 1: Backend Setup**
```bash
# Open Terminal/Command Prompt
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Step 2: Frontend Setup**
```bash
# Open another Terminal
cd frontend

# Install dependencies
npm install
```

---

## ▶️ Running the Application

### Option 1: Automatic Start (Recommended) ⚡

**Windows Users:**
```
Double-click: start.bat
→ Two terminals will open automatically
→ Wait 5 seconds
→ Open browser to http://localhost:3000
```

### Option 2: Manual Start 🔧

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Mac/Linux

python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

**Open Browser:**
```
http://localhost:3000
```

---

## 🎯 Using the Application

### Step 1: Upload Datasets 📤

```
┌─────────────────────────────────────────┐
│   Aadhaar Data Analytics Dashboard     │
├─────────────────────────────────────────┤
│                                         │
│  ┌───────────┐ ┌───────────┐ ┌────────┐│
│  │Biometric  │ │Enrollment │ │Demo-   ││
│  │Data       │ │Data       │ │graphic ││
│  │           │ │           │ │Data    ││
│  │ Click or  │ │ Click or  │ │Click or││
│  │ Drag File │ │ Drag File │ │Drag    ││
│  │           │ │           │ │File    ││
│  └───────────┘ └───────────┘ └────────┘│
│                                         │
└─────────────────────────────────────────┘
```

**What to upload:**
- **Biometric Data**: `sample_data/biometric_sample.csv`
- **Enrollment Data**: `sample_data/enrollment_sample.csv`
- **Demographic Data**: `sample_data/demographic_sample.csv`

**Required columns in each file:**
- `date` - Date field
- `state` - State name
- `district` - District name

### Step 2: Consolidate Data 🔗

```
After all 3 files are uploaded:

┌─────────────────────────────────────────┐
│  ✓ All datasets uploaded successfully!  │
│                                         │
│  ┌───────────────────────────────────┐ │
│  │  Consolidate & Analyze Data       │ │
│  └───────────────────────────────────┘ │
└─────────────────────────────────────────┘
                   ↓
           Click this button
```

### Step 3: Explore Dashboard 📊

```
┌─────────────────────────────────────────────────────┐
│  Data Analytics Dashboard                          │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐     │
│  │Records │ │States  │ │District│ │Pin Code│     │
│  │ 3,000  │ │  15    │ │  100   │ │  500   │     │
│  └────────┘ └────────┘ └────────┘ └────────┘     │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │  Run ML Analysis  │  Export Excel  │ CSV   │  │
│  └─────────────────────────────────────────────┘  │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │  Hierarchical Navigation                    │  │
│  │  Date → State → District → Pin Code        │  │
│  └─────────────────────────────────────────────┘  │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐              │
│  │    Charts    │  │     Map      │              │
│  │  📊 📈 📉   │  │   🗺️        │              │
│  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────┘
```

### Step 4: Run ML Analysis 🤖

```
Click "Run ML Analysis" button

Results displayed:
┌─────────────────────────────────────┐
│  AI & Machine Learning Insights     │
├─────────────────────────────────────┤
│  • District Clustering              │
│    → 3 clusters identified          │
│    → Urban, Semi-urban, Rural       │
│                                     │
│  • Anomaly Detection                │
│    → 50 anomalies found (2.5%)      │
│    → Top anomalous districts listed │
│                                     │
│  • Age Group Patterns               │
│    → Dominant: 18-25 (35%)          │
│                                     │
│  • State Trends                     │
│    → Top state: Maharashtra         │
│                                     │
│  • AI Recommendations               │
│    ✓ 5 actionable insights          │
└─────────────────────────────────────┘
```

### Step 5: Navigate Hierarchically 🔍

```
Select filters in order:

1. Date (2024-01-15)
   ↓
2. State (Maharashtra)
   ↓
3. District (Mumbai)
   ↓
4. Pin Code (400001)

Charts and maps update automatically!
```

### Step 6: Export Data 💾

```
Click export buttons:

┌──────────────┐  ┌──────────────┐
│ Export Excel │  │  Export CSV  │
└──────────────┘  └──────────────┘
        ↓                 ↓
   .xlsx file        .csv file
   downloaded        downloaded
```

---

## 📈 Visual Feature Guide

### File Upload Screen
```
+------------------------------------------+
|  Aadhaar Data Analytics Dashboard       |
+------------------------------------------+
|                                          |
|  Upload your three datasets:             |
|                                          |
|  +------------+  +------------+  +-----+ |
|  | Biometric  |  | Enrollment |  |Demo | |
|  |   Data     |  |    Data    |  |Data | |
|  |            |  |            |  |     | |
|  | Drag & Drop|  | Drag & Drop|  |D&D  | |
|  | or Click   |  | or Click   |  |Click| |
|  |            |  |            |  |     | |
|  | CSV, Excel |  | CSV, Excel |  |CSV  | |
|  +------------+  +------------+  +-----+ |
|                                          |
|  Status:                                 |
|  ✓ Biometric uploaded (100 rows)        |
|  ✓ Enrollment uploaded (100 rows)       |
|  ✓ Demographic uploaded (100 rows)      |
|                                          |
|  [Consolidate & Analyze Data]            |
+------------------------------------------+
```

### Dashboard Screen
```
+------------------------------------------------------+
|  Dashboard  |  [Back to Upload]  [Export] [ML Run]  |
+------------------------------------------------------+
|                                                      |
|  Stats:   Records: 3000 | States: 15 | Districts: 100|
|                                                      |
|  +------------------------+  +----------------------+|
|  | Hierarchical Navigator |  | ML Insights Panel   ||
|  | ┌──────────────────┐  |  | • Clusters          ||
|  | │ Dates  → States  │  |  | • Anomalies         ||
|  | │ 2024   → Maha... │  |  | • Age Patterns      ||
|  | │        → Karnataka  |  | • Recommendations   ||
|  | └──────────────────┘  |  +----------------------+|
|  | ┌──────────────────┐  |                          |
|  | │Districts→ Pins   │  |                          |
|  | │ Mumbai → 400001  │  |                          |
|  | └──────────────────┘  |                          |
|  +------------------------+                          |
|                                                      |
|  +----------------------+  +------------------------+|
|  | Charts               |  | Map                   ||
|  | ┌─────┐ ┌─────┐    |  | ┌──────────────────┐  ||
|  | │ Bar │ │ Pie │    |  | │  🗺️ India Map   │  ||
|  | └─────┘ └─────┘    |  | │  with markers     │  ||
|  | ┌─────┐ ┌─────┐    |  | │  Click to explore │  ||
|  | │Line │ │ Bar │    |  | └──────────────────┘  ||
|  | └─────┘ └─────┘    |  |                        ||
|  +----------------------+  +------------------------+|
+------------------------------------------------------+
```

---

## 🎮 Interactive Elements

### Clickable
- ✅ Upload boxes (click to browse files)
- ✅ Buttons (Consolidate, Run ML, Export)
- ✅ Hierarchical filters (Date, State, District, Pin)
- ✅ Chart legends
- ✅ Map markers

### Hoverable
- ✅ Map markers (show details)
- ✅ Chart segments (show values)
- ✅ Buttons (color change)
- ✅ Cards (shadow effect)

### Drag & Drop
- ✅ File upload zones
- ✅ Visual feedback when dragging

---

## 🎨 Color Guide

```
Primary Color:    Blue (#2563eb)    → Buttons, links
Secondary Color:  Green (#10b981)   → Success states
Warning Color:    Orange (#f59e0b)  → Warnings
Danger Color:     Red (#ef4444)     → Errors, anomalies
Background:       Light Gray        → Page background
Cards:            White             → Content areas
```

---

## 📊 Sample Data Walkthrough

**Using the provided sample data:**

1. **Start application** → See upload screen
2. **Upload biometric_sample.csv** → Shows "✓ 20 rows"
3. **Upload enrollment_sample.csv** → Shows "✓ 20 rows"
4. **Upload demographic_sample.csv** → Shows "✓ 20 rows"
5. **Click "Consolidate"** → Processing...
6. **Dashboard loads** → Shows consolidated data
7. **See statistics** → 20 records, 9 states, 13 districts
8. **Click "Run ML Analysis"** → AI insights appear
9. **Navigate hierarchy** → Select date, state, district
10. **View charts** → Age groups, states, districts, timeline
11. **Explore map** → See markers for each district
12. **Export data** → Download Excel or CSV

---

## ⏱️ Time Estimates

| Task | Time |
|------|------|
| First-time setup | 5-10 min |
| Starting app | 30 sec |
| Upload 3 files | 1 min |
| Consolidation | 5 sec |
| ML Analysis | 10 sec |
| Exploring dashboard | 5+ min |
| Export data | 5 sec |

---

## 🎯 Quick Success Path

```
1. Run: setup.bat (first time only)
   ⏱️ 5 minutes
   
2. Run: start.bat
   ⏱️ 30 seconds
   
3. Open: http://localhost:3000
   ⏱️ Instant
   
4. Upload sample files
   ⏱️ 1 minute
   
5. Click "Consolidate & Analyze Data"
   ⏱️ 5 seconds
   
6. Click "Run ML Analysis"
   ⏱️ 10 seconds
   
7. Explore! 🎉
   ⏱️ Unlimited

Total time to first insights: ~7 minutes!
```

---

## 💡 Pro Tips

1. **Use sample data first** - Verify setup works
2. **Keep terminals open** - See real-time logs
3. **Try filters** - Explore hierarchical navigation
4. **Run ML analysis** - Get AI-powered insights
5. **Export data** - Save consolidated results
6. **Experiment** - Upload your own CSV/Excel files

---

## 🚨 What to Expect

### Normal Behavior ✅
- Upload takes 1-2 seconds
- Consolidation takes 5-10 seconds
- ML analysis takes 10-15 seconds
- Charts update immediately
- Map loads within 2 seconds

### If Something's Wrong ❌
- Upload stuck → Check file format
- Charts empty → Click "Consolidate" first
- Map not loading → Check internet connection
- Slow performance → Use filters to reduce data

---

## 📞 Need Help?

1. **Quick issues?** → See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. **Setup problems?** → Rerun setup.bat
3. **Feature questions?** → Check [FEATURES.md](FEATURES.md)
4. **How it works?** → Read [ARCHITECTURE.md](ARCHITECTURE.md)

---

**You're ready to start! 🎉**

**Next:** Double-click `start.bat` or run manual commands above.

**Then:** Open http://localhost:3000 and upload sample data!
