# Backend Setup Instructions

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

Or if you're using a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Server

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The server will start at `http://localhost:8000`

## API Endpoints

### POST `/pipelines/parse`
Accepts a pipeline with nodes and edges, returns analysis results.

**Request Body:**
```json
{
  "nodes": [
    {
      "id": "text-1",
      "type": "text",
      "position": {"x": 100, "y": 100},
      "data": {}
    }
  ],
  "edges": [
    {
      "source": "input-1",
      "target": "text-1"
    }
  ]
}
```

**Response:**
```json
{
  "num_nodes": 2,
  "num_edges": 1,
  "is_dag": true
}
```

## Testing

You can test the API using curl:
```bash
curl -X POST "http://localhost:8000/pipelines/parse" \
  -H "Content-Type: application/json" \
  -d '{
    "nodes": [{"id": "node1", "type": "input", "position": {"x": 0, "y": 0}, "data": {}}],
    "edges": []
  }'
```

Or visit `http://localhost:8000/docs` for interactive API documentation.
