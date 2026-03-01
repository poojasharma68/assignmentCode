# Part 4: Backend Integration - Testing Guide

## Setup

### 1. Start the Backend Server

Open a terminal and navigate to the backend folder:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

The backend should start at `http://localhost:8000`

### 2. Start the Frontend

Open another terminal and navigate to the frontend folder:
```bash
cd frontend
npm start
```

The frontend should start at `http://localhost:3000`

---

## Testing Scenarios

### Test 1: Simple Pipeline (Should be DAG)

**Steps:**
1. Drag an "Input" node onto the canvas
2. Drag a "Text" node onto the canvas
3. Connect the Input node's output (right side) to the Text node's input (left side)
4. Click "Submit Pipeline" button
5. **Expected Alert:**
   ```
   Pipeline Analysis Results
   
   📊 Number of Nodes: 2
   🔗 Number of Edges: 1
   🔄 Is DAG: ✓ Yes, this is a valid DAG
   ```

---

### Test 2: Linear Pipeline (Should be DAG)

**Steps:**
1. Create: Input → Text → Output
2. Connect them in sequence
3. Click "Submit Pipeline"
4. **Expected:** 
   - Nodes: 3
   - Edges: 2
   - Is DAG: ✓ Yes

---

### Test 3: Pipeline with Cycles (Should NOT be DAG)

**Steps:**
1. Create two nodes: Node A and Node B
2. Connect A → B
3. Connect B → A (creating a cycle)
4. Click "Submit Pipeline"
5. **Expected:**
   ```
   📊 Number of Nodes: 2
   🔗 Number of Edges: 2
   🔄 Is DAG: ✗ No, this pipeline contains cycles
   ```

---

### Test 4: Empty Pipeline

**Steps:**
1. Don't add any nodes
2. Click "Submit Pipeline"
3. **Expected:**
   ```
   📊 Number of Nodes: 0
   🔗 Number of Edges: 0
   🔄 Is DAG: ✓ Yes, this is a valid DAG
   ```

---

### Test 5: Single Node (No Edges)

**Steps:**
1. Add only one node (no connections)
2. Click "Submit Pipeline"
3. **Expected:**
   ```
   📊 Number of Nodes: 1
   🔗 Number of Edges: 0
   🔄 Is DAG: ✓ Yes, this is a valid DAG
   ```

---

### Test 6: Complex DAG

**Steps:**
1. Create a more complex pipeline:
   ```
   Input1 ──┐
            ├──→ Text ──→ Output
   Input2 ──┘
   ```
2. Click "Submit Pipeline"
3. **Expected:**
   - Nodes: 4
   - Edges: 3
   - Is DAG: ✓ Yes

---

### Test 7: Complex Cycle

**Steps:**
1. Create: A → B → C → A (cycle)
2. Click "Submit Pipeline"
3. **Expected:**
   - Is DAG: ✗ No, this pipeline contains cycles

---

### Test 8: Error Handling (Backend Not Running)

**Steps:**
1. Stop the backend server
2. Create some nodes and edges
3. Click "Submit Pipeline"
4. **Expected:** Error alert with helpful message about backend not running

---

## Verification Checklist

- [ ] Submit button sends nodes and edges to backend
- [ ] Backend correctly counts nodes
- [ ] Backend correctly counts edges
- [ ] Backend correctly identifies DAGs
- [ ] Backend correctly identifies cycles
- [ ] Alert displays results in user-friendly format
- [ ] Error handling works when backend is down
- [ ] CORS is properly configured (no CORS errors in console)

---

## API Testing (Optional)

You can also test the API directly using curl:

```bash
# Simple DAG
curl -X POST "http://localhost:8000/pipelines/parse" \
  -H "Content-Type: application/json" \
  -d '{
    "nodes": [
      {"id": "node1", "type": "input", "position": {"x": 0, "y": 0}, "data": {}},
      {"id": "node2", "type": "text", "position": {"x": 100, "y": 0}, "data": {}}
    ],
    "edges": [
      {"source": "node1", "target": "node2"}
    ]
  }'

# Should return:
# {"num_nodes":2,"num_edges":1,"is_dag":true}
```

Or visit `http://localhost:8000/docs` for interactive API documentation.

---

## Troubleshooting

### Backend won't start:
- Make sure Python 3.7+ is installed
- Install dependencies: `pip install -r requirements.txt`
- Check if port 8000 is already in use

### CORS errors:
- Make sure backend CORS middleware is configured
- Check that frontend is running on `http://localhost:3000`

### Connection refused:
- Verify backend is running on port 8000
- Check backend terminal for errors
- Try accessing `http://localhost:8000` in browser (should see `{"Ping":"Pong"}`)

### Alert not showing:
- Check browser console for errors
- Verify network tab shows the POST request
- Check that response format matches expected structure
