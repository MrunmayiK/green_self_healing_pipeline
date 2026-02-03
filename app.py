from flask import Flask
import time
import os

app = Flask(__name__)

@app.route('/')
def hello():
    # Wasteful: CPU-intensive Fibonacci (no memoization)
    def fib(n):
        if n <= 1: return n
        return fib(n-1) + fib(n-2)
    
    result = fib(35)  # ~10s CPU burn
    time.sleep(2)  # Artificial delay
    return f"Fib(35) = {result} (High energy baseline)"

@app.route('/heavy')
def heavy():
    # Simulate memory/IO waste
    data = [i**2 for i in range(1000000)] * 10
    time.sleep(5)
    return "Heavy computation done"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
