# Pipeline Builder

A visual pipeline builder with React frontend and FastAPI backend.

## 🚀 Quick Start - एक Command से सब कुछ (One Command Setup)

### Windows (सबसे आसान):

**पहली बार (First Time Setup):**
```bash
setup.bat
```

**हर बार Start करने के लिए:**
```bash
start.bat
```

### Linux/Mac:
```bash
chmod +x start.sh
./start.sh
```

### या Manual (अगर scripts काम न करें):

**Frontend folder से:**
```bash
cd frontend
npm install          # पहली बार
npm run start:all    # हर बार
```

यह automatically दोनों servers start करेगा:
- ✅ Backend: `http://localhost:8000`
- ✅ Frontend: `http://localhost:3000`

### Option 2: Manual Setup

**Terminal 1 - Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm start
```

## How It Works

The frontend is configured with a proxy that forwards API requests to the backend:
- Frontend runs on: `http://localhost:3000`
- Backend runs on: `http://localhost:8000`
- API requests from frontend are automatically proxied to backend

## Access the Application

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## Features

- ✅ Node abstraction for easy node creation
- ✅ Dynamic Text node with variable extraction
- ✅ Pipeline validation (DAG detection)
- ✅ Modern, clean UI
- ✅ Backend integration with FastAPI

## Project Structure

```
.
├── frontend/          # React frontend
│   ├── src/
│   │   ├── nodes/    # Node components
│   │   ├── App.js
│   │   └── ...
│   └── package.json
├── backend/          # FastAPI backend
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## Troubleshooting

### Port Already in Use
If port 3000 or 8000 is already in use:
- **Frontend:** Change port by setting `PORT=3001 npm start`
- **Backend:** Change port with `uvicorn main:app --reload --port 8001`

### CORS Issues
The backend is configured with CORS. If you still see CORS errors, make sure:
- Backend is running on port 8000
- Frontend proxy is configured correctly in `package.json`

### Backend Not Starting
- Make sure Python 3.7+ is installed
- Install dependencies: `pip install -r requirements.txt`
- Check if port 8000 is available
