# Troubleshooting Guide - 404 Error

## Issue: Getting 404 error when submitting pipeline

### Step 1: Verify Backend is Running

1. **Check if backend is running:**
   ```bash
   # Open a new terminal
   curl http://localhost:8000/health
   # Or visit in browser: http://localhost:8000/health
   ```

2. **If not running, start it:**
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

   You should see:
   ```
   INFO:     Uvicorn running on http://127.0.0.1:8000
   ```

### Step 2: Test Backend Endpoint

Run the test script:
```bash
python test_backend.py
```

Or manually test with curl:
```bash
curl -X POST "http://localhost:8000/pipelines/parse" \
  -H "Content-Type: application/json" \
  -d '{
    "nodes": [{"id": "node1", "type": "input", "position": {"x": 0, "y": 0}, "data": {}}],
    "edges": []
  }'
```

Expected response:
```json
{"num_nodes":1,"num_edges":0,"is_dag":true}
```

### Step 3: Check Browser Console

1. Open browser DevTools (F12)
2. Go to Console tab
3. Click "Submit Pipeline"
4. Check for error messages
5. Go to Network tab and check the request:
   - URL should be: `http://localhost:8000/pipelines/parse`
   - Method: POST
   - Status: Should be 200 (not 404)

### Step 4: Common Issues

#### Issue: Backend not running
**Solution:** Start the backend server first

#### Issue: Port 8000 already in use
**Solution:** 
```bash
# Find what's using port 8000
# Windows:
netstat -ano | findstr :8000

# Kill the process or change backend port:
uvicorn main:app --reload --port 8001
# Then update frontend/src/submit.js to use port 8001
```

#### Issue: CORS errors
**Solution:** Backend CORS is already configured. If you still see CORS errors:
- Make sure backend is running
- Check browser console for specific CORS error
- Verify backend/main.py has CORS middleware enabled

#### Issue: 404 on /pipelines/parse
**Possible causes:**
1. Backend not running
2. Wrong URL in frontend
3. Backend route not registered

**Solution:**
- Verify backend is running: `curl http://localhost:8000/`
- Check backend logs for route registration
- Verify the endpoint exists in `backend/main.py`

### Step 5: Verify Request Format

The frontend sends:
```json
{
  "nodes": [...],
  "edges": [...]
}
```

The backend expects:
```python
class PipelineRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
```

This should match. Check browser Network tab to see the actual request being sent.

### Step 6: Check Backend Logs

When you click Submit, check the backend terminal for:
- Request received
- Any error messages
- Route matching

If you see nothing, the request isn't reaching the backend.

### Quick Fix Checklist

- [ ] Backend is running (`uvicorn main:app --reload`)
- [ ] Backend responds to `http://localhost:8000/health`
- [ ] Frontend is using correct URL (`http://localhost:8000/pipelines/parse`)
- [ ] Request method is POST
- [ ] Content-Type header is `application/json`
- [ ] Request body has `nodes` and `edges` fields
- [ ] No CORS errors in browser console
- [ ] Backend logs show the request

### Still Not Working?

1. **Check browser Network tab:**
   - What URL is being called?
   - What's the response status?
   - What's the response body?

2. **Check backend terminal:**
   - Is the request being received?
   - Any error messages?

3. **Try direct API call:**
   ```bash
   curl -X POST "http://localhost:8000/pipelines/parse" \
     -H "Content-Type: application/json" \
     -d '{"nodes":[],"edges":[]}'
   ```

4. **Check FastAPI docs:**
   Visit `http://localhost:8000/docs` and test the endpoint there.
