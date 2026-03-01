#!/usr/bin/env python3
"""
Quick test script to verify the backend is working correctly.
Run this after starting the backend server.
"""

import requests
import json

BACKEND_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint"""
    print("Testing /health endpoint...")
    try:
        response = requests.get(f"{BACKEND_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_parse_endpoint():
    """Test the /pipelines/parse endpoint"""
    print("\nTesting /pipelines/parse endpoint...")
    
    test_data = {
        "nodes": [
            {
                "id": "node1",
                "type": "input",
                "position": {"x": 0, "y": 0},
                "data": {}
            },
            {
                "id": "node2",
                "type": "text",
                "position": {"x": 100, "y": 0},
                "data": {}
            }
        ],
        "edges": [
            {
                "source": "node1",
                "target": "node2"
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{BACKEND_URL}/pipelines/parse",
            headers={"Content-Type": "application/json"},
            json=test_data
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
            print(f"\n✓ Nodes: {result.get('num_nodes')}")
            print(f"✓ Edges: {result.get('num_edges')}")
            print(f"✓ Is DAG: {result.get('is_dag')}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Backend API Test")
    print("=" * 50)
    
    health_ok = test_health()
    parse_ok = test_parse_endpoint()
    
    print("\n" + "=" * 50)
    if health_ok and parse_ok:
        print("✓ All tests passed!")
    else:
        print("✗ Some tests failed. Make sure backend is running.")
    print("=" * 50)
