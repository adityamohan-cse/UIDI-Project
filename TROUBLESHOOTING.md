# Troubleshooting Guide

## Common Issues and Solutions

### 🔴 Backend Issues

#### Issue: "Python is not recognized"
**Cause:** Python not installed or not in PATH
**Solution:**
1. Download Python 3.8+ from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Restart terminal
4. Verify: `python --version`

#### Issue: "pip: command not found"
**Cause:** pip not installed with Python
**Solution:**
```bash
# Windows
python -m ensurepip --upgrade

# Linux/Mac
sudo apt-get install python3-pip  # Ubuntu/Debian
brew install python3              # Mac
```

#### Issue: "ModuleNotFoundError: No module named 'flask'"
**Cause:** Dependencies not installed
**Solution:**
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

#### Issue: "Address already in use (Port 5000)"
**Cause:** Another application using port 5000
**Solution:**
```bash
# Option 1: Kill the process
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9

# Option 2: Change port in backend/app.py
# Line: app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

#### Issue: "Virtual environment not activating"
**Solution:**
```bash
# Windows PowerShell (if Scripts not allowed)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Or use Command Prompt instead
cmd
venv\Scripts\activate
```

#### Issue: "Upload fails with 'No file provided'"
**Cause:** File not being sent correctly
**Solution:**
- Check file format (must be .csv, .xlsx, or .xls)
- Verify file is not corrupted
- Check file size (must be under 100MB)
- Try different browser

---

### 🔵 Frontend Issues

#### Issue: "npm: command not found"
**Cause:** Node.js not installed
**Solution:**
1. Download Node.js 16+ from https://nodejs.org/
2. Install and restart terminal
3. Verify: `node --version` and `npm --version`

#### Issue: "Module not found: Can't resolve 'react'"
**Cause:** Dependencies not installed
**Solution:**
```bash
cd frontend
rm -rf node_modules package-lock.json  # Clean install
npm install
```

#### Issue: "Port 3000 already in use"
**Cause:** Another app using port 3000
**Solution:**
```bash
# Option 1: Kill the process
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9

# Option 2: Use different port
# Edit frontend/vite.config.ts
server: {
  port: 3001,  // Changed to 3001
  ...
}
```

#### Issue: "CORS error when calling API"
**Cause:** Backend not running or CORS not configured
**Solution:**
1. Ensure backend is running on port 5000
2. Check `flask-cors` is installed: `pip show flask-cors`
3. Verify frontend proxy in `vite.config.ts`
4. Restart both servers

#### Issue: "White screen / Nothing displays"
**Cause:** Build error or missing dependencies
**Solution:**
```bash
# Check browser console (F12) for errors
# Common fixes:

# 1. Clear cache
Ctrl+Shift+R (Windows)
Cmd+Shift+R (Mac)

# 2. Rebuild
cd frontend
npm run build
npm run dev

# 3. Check if backend is running
# Visit http://localhost:5000/api/health
```

#### Issue: "TypeScript errors during build"
**Cause:** Type mismatches or outdated types
**Solution:**
```bash
cd frontend
npm install --save-dev @types/react @types/react-dom @types/leaflet
npm run dev
```

---

### 🟡 Data & Upload Issues

#### Issue: "Missing required columns error"
**Cause:** CSV/Excel missing date, state, or district columns
**Solution:**
- Ensure your file has these columns: `date`, `state`, `district`
- Column names are case-insensitive but must match
- Check for extra spaces in column names
- Example valid headers:
  ```csv
  date,state,district,pin_code,age_group
  ```

#### Issue: "Invalid date format"
**Cause:** Date not recognized
**Solution:**
- Use standard formats: 
  - `2024-01-15`
  - `01/15/2024`
  - `15-Jan-2024`
- Avoid ambiguous formats like `15/01/24`

#### Issue: "File upload stuck at 'Uploading...'"
**Cause:** File too large or server timeout
**Solution:**
- Check file size (max 100MB)
- Split large files into smaller chunks
- Increase timeout in `frontend/src/services/api.ts`:
  ```typescript
  const api = axios.create({
    baseURL: API_BASE_URL,
    timeout: 60000,  // Increase to 60 seconds
  });
  ```

#### Issue: "Consolidation fails"
**Cause:** Datasets have incompatible structures
**Solution:**
- Ensure all three datasets have `date`, `state`, `district`
- Dates should be in the same format across files
- Check for duplicate columns with different names

---

### 🟢 Visualization Issues

#### Issue: "Charts not displaying"
**Cause:** Missing or empty data
**Solution:**
1. Check browser console for errors
2. Ensure data is consolidated (click "Consolidate & Analyze Data")
3. Try filtering to a specific date/state
4. Refresh the page

#### Issue: "Map not loading"
**Cause:** Leaflet CSS not loaded or coordinates missing
**Solution:**
1. Check network tab for failed requests
2. Ensure internet connection (map tiles load from OpenStreetMap)
3. Add this to `frontend/index.html` if missing:
   ```html
   <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
   ```

#### Issue: "Markers not appearing on map"
**Cause:** Invalid coordinates or no data
**Solution:**
- Check if data has state names that match coordinates
- Try different filters
- Verify in browser console: Network tab → `/api/visualization/map`

#### Issue: "ML Analysis fails"
**Cause:** Insufficient data or scikit-learn error
**Solution:**
- Ensure at least 3 different districts in dataset
- Check backend terminal for error messages
- Verify scikit-learn is installed: `pip show scikit-learn`

---

### 🟣 Performance Issues

#### Issue: "App is slow with large datasets"
**Cause:** Processing large amounts of data in browser
**Solution:**
1. Use filters to reduce data volume
2. Increase backend processing by using sampling:
   ```python
   # In data_processor.py
   if len(df) > 10000:
       df = df.sample(10000)  # Sample 10k records
   ```
3. Consider pagination for large tables

#### Issue: "Browser freezes during upload"
**Cause:** Very large file processing
**Solution:**
- Split file into smaller parts
- Use CSV instead of Excel (faster parsing)
- Close other browser tabs to free memory

#### Issue: "Memory error in backend"
**Cause:** Dataset too large for available RAM
**Solution:**
```python
# In data_processor.py, use chunking:
chunks = pd.read_csv(filepath, chunksize=10000)
df = pd.concat(chunks, ignore_index=True)
```

---

### ⚫ Environment Issues

#### Issue: "Different Python version"
**Cause:** Multiple Python installations
**Solution:**
```bash
# Use specific Python version
python3.8 -m venv venv
# or
py -3.8 -m venv venv
```

#### Issue: "Node/npm version mismatch"
**Cause:** Old Node.js version
**Solution:**
```bash
# Check version
node --version  # Should be 16+

# Upgrade Node.js
# Download latest from nodejs.org
# Or use nvm (Node Version Manager)
```

#### Issue: "Windows script execution blocked"
**Cause:** PowerShell execution policy
**Solution:**
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine

# Or use Command Prompt (cmd) instead of PowerShell
```

---

### 🔧 Development Issues

#### Issue: "Hot reload not working"
**Cause:** Vite watch not detecting changes
**Solution:**
```bash
# Stop dev server
# Delete .vite cache
rm -rf frontend/.vite

# Restart
cd frontend
npm run dev
```

#### Issue: "TypeScript errors but app works"
**Cause:** Type definitions out of sync
**Solution:**
```bash
cd frontend
# Regenerate types
npx tsc --noEmit

# Or disable strict mode temporarily in tsconfig.json
"strict": false
```

#### Issue: "CSS not updating"
**Cause:** Browser cache
**Solution:**
- Hard refresh: Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac)
- Clear browser cache
- Disable cache in DevTools (F12 → Network tab)

---

## 🆘 Still Having Issues?

### 1. Check Logs

**Backend logs:**
```bash
cd backend
python app.py
# Watch terminal for error messages
```

**Frontend logs:**
```bash
cd frontend
npm run dev
# Watch terminal for errors
# Also check browser console (F12)
```

### 2. Verify Installation

**Backend:**
```bash
cd backend
venv\Scripts\activate
pip list  # Check installed packages
python --version  # Should be 3.8+
```

**Frontend:**
```bash
cd frontend
npm list --depth=0  # Check installed packages
node --version  # Should be 16+
npm --version
```

### 3. Fresh Installation

**Complete reset:**
```bash
# Backend
cd backend
rm -rf venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### 4. Test with Sample Data

Use the provided sample data to verify basic functionality:
```
sample_data/
├── biometric_sample.csv
├── enrollment_sample.csv
└── demographic_sample.csv
```

If sample data works but your data doesn't, the issue is with your data format.

### 5. Browser Compatibility

**Tested on:**
- ✅ Chrome 100+
- ✅ Firefox 100+
- ✅ Edge 100+
- ⚠️ Safari 15+ (may have issues with some features)

**Not supported:**
- ❌ Internet Explorer
- ❌ Very old browser versions

---

## 📝 Debug Checklist

Before reporting an issue, verify:

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 16+ installed (`node --version`)
- [ ] Backend virtual environment activated
- [ ] Backend dependencies installed (`pip list`)
- [ ] Frontend dependencies installed (`npm list`)
- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] No firewall blocking localhost connections
- [ ] Browser console shows no errors (F12)
- [ ] Sample data works correctly
- [ ] Tried hard refresh (Ctrl+Shift+R)

---

## 💡 Tips for Success

1. **Always activate virtual environment** before running backend
2. **Keep terminal windows open** to see error messages
3. **Use sample data first** to verify setup
4. **Check browser console** (F12) for frontend errors
5. **Read error messages carefully** - they usually tell you what's wrong
6. **Restart servers** if something seems stuck
7. **Clear browser cache** if UI doesn't update

---

## 🎯 Quick Fixes Summary

| Problem | Quick Fix |
|---------|-----------|
| Backend won't start | Activate venv, install requirements |
| Frontend won't start | npm install, check port 3000 |
| Upload fails | Check file format and size |
| Charts empty | Consolidate data first |
| Map not loading | Check internet connection |
| Slow performance | Use filters, smaller dataset |
| CORS error | Ensure backend is running |
| White screen | Check console, rebuild |

---

**Most issues are resolved by:**
1. Activating virtual environment
2. Installing dependencies
3. Checking ports are free
4. Using correct file formats
5. Reading error messages

If all else fails, delete everything and start fresh with `setup.bat`!
