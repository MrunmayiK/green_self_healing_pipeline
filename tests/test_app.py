import pytest
import requests
import time
from app import fib  # Import wasteful fib

def test_hello_endpoint():
    """Sequential, slow test - baseline high energy"""
    time.sleep(3)  # Simulate slow external calls
    response = requests.get('http://localhost:5000/')
    assert response.status_code == 200
    assert 'Fib(35)' in response.text

def test_heavy_endpoint():
    """Memory-intensive test"""
    response = requests.get('http://localhost:5000/heavy')
    assert response.status_code == 200
    time.sleep(4)  # Sequential delay

@pytest.fixture
def waste_time():
    """Fixture doing unnecessary work"""
    for _ in range(10000):
        fib(30)  # CPU burn in fixture

def test_wasteful_baseline(waste_time):
    """Worst-case: CPU + fixture + sleep"""
    time.sleep(5)
    assert True  # Always passes, just burns energy
