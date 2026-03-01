# Quick Start Guide (हिंदी/English)

## एक Command से सब कुछ चलाएं (Run Everything with One Command)

### Windows के लिए:

**पहली बार setup:**
```bash
setup.bat
```
यह सभी dependencies install करेगा (frontend और backend दोनों)

**फिर हर बार start करने के लिए:**
```bash
start.bat
```
या
```bash
cd frontend
npm run start:all
```

### Linux/Mac के लिए:

```bash
chmod +x start.sh
./start.sh
```

---

## Step-by-Step (विस्तार से)

### Option 1: Automatic Setup (सबसे आसान)

1. **Root folder में जाएं:**
   ```bash
   cd drive-download-20260225T152414Z-1-001
   ```

2. **Setup चलाएं (पहली बार):**
   ```bash
   setup.bat
   ```
   यह install करेगा:
   - Frontend dependencies (npm packages)
   - Backend dependencies (Python packages)

3. **Start करें:**
   ```bash
   start.bat
   ```

### Option 2: Manual Setup (अगर automatic काम न करे)

**Terminal 1 - Frontend:**
```bash
cd frontend
npm install
npm start
```

**Terminal 2 - Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## क्या होगा (What Will Happen)

जब आप `start.bat` चलाएंगे:

1. ✅ Backend start होगा → `http://localhost:8000`
2. ✅ Frontend start होगा → `http://localhost:3000`
3. ✅ Browser automatically खुलेगा
4. ✅ दोनों एक साथ चलेंगे

**Stop करने के लिए:** `Ctrl + C` दबाएं

---

## Troubleshooting (अगर problem हो)

### Problem: "npm not found"
**Solution:** Node.js install करें: https://nodejs.org/

### Problem: "python not found" या "pip not found"
**Solution:** Python install करें: https://www.python.org/
- Install करते समय "Add Python to PATH" checkbox check करें

### Problem: "port 8000 already in use"
**Solution:** 
```bash
# Windows में port check करें:
netstat -ano | findstr :8000

# या backend को different port पर चलाएं:
cd backend
uvicorn main:app --reload --port 8001
```

### Problem: Backend start नहीं हो रहा
**Solution:**
```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

### Problem: Frontend start नहीं हो रहा
**Solution:**
```bash
cd frontend
npm install
npm start
```

---

## Verify करें (Check करें कि सब चल रहा है)

1. **Backend check:**
   - Browser में जाएं: `http://localhost:8000`
   - या: `http://localhost:8000/health`
   - Response: `{"status":"ok","message":"Backend is healthy"}`

2. **Frontend check:**
   - Browser में जाएं: `http://localhost:3000`
   - Application दिखनी चाहिए

3. **API Docs:**
   - `http://localhost:8000/docs`
   - FastAPI automatic documentation

---

## Important Notes

- ✅ Backend port: **8000**
- ✅ Frontend port: **3000**
- ✅ दोनों एक साथ चलने चाहिए
- ✅ Browser console (F12) में errors check करें
- ✅ Backend terminal में logs देखें

---

## Commands Summary

```bash
# पहली बार setup
setup.bat

# हर बार start करने के लिए
start.bat

# या frontend folder से
cd frontend
npm run start:all
```

---

## Help चाहिए?

1. Browser console check करें (F12)
2. Backend terminal में errors देखें
3. `test_backend.py` चलाकर backend test करें
4. `TROUBLESHOOTING.md` file देखें
