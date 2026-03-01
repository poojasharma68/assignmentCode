from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request models
class Node(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any]
    width: Optional[float] = None
    height: Optional[float] = None
    style: Optional[Dict[str, Any]] = None

class Edge(BaseModel):
    id: Optional[str] = None
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None

class PipelineRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

def is_dag(nodes: List[Dict], edges: List[Dict]) -> bool:
    """
    Check if the graph is a Directed Acyclic Graph (DAG) using DFS cycle detection.
    Returns True if the graph is a DAG (no cycles), False otherwise.
    """
    # Build adjacency list from edges
    node_ids = {node['id'] for node in nodes}
    graph = {node_id: [] for node_id in node_ids}
    
    for edge in edges:
        source = edge.get('source')
        target = edge.get('target')
        if source in graph and target in graph:
            graph[source].append(target)
    
    # Colors: 0 = white (unvisited), 1 = gray (visiting), 2 = black (visited)
    color = {node_id: 0 for node_id in node_ids}
    
    def has_cycle(node_id: str) -> bool:
        """DFS to detect cycles"""
        if color[node_id] == 1:  # Gray - back edge found, cycle exists
            return True
        if color[node_id] == 2:  # Black - already processed
            return False
        
        color[node_id] = 1  # Mark as gray (visiting)
        
        for neighbor in graph[node_id]:
            if has_cycle(neighbor):
                return True
        
        color[node_id] = 2  # Mark as black (visited)
        return False
    
    # Check for cycles starting from each unvisited node
    for node_id in node_ids:
        if color[node_id] == 0:
            if has_cycle(node_id):
                return False
    
    return True

@app.get('/')
def read_root():
    return {'Ping': 'Pong', 'status': 'Backend is running'}

@app.get('/health')
def health_check():
    return {'status': 'ok', 'message': 'Backend is healthy'}

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: PipelineRequest):
    """
    Parse the pipeline and return node count, edge count, and DAG status.
    """
    nodes = [node.dict() for node in pipeline.nodes]
    edges = [edge.dict() for edge in pipeline.edges]
    
    num_nodes = len(nodes)
    num_edges = len(edges)
    is_dag_result = is_dag(nodes, edges)
    
    return {
        'num_nodes': num_nodes,
        'num_edges': num_edges,
        'is_dag': is_dag_result
    }
