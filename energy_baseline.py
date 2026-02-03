#!/usr/bin/env python3
"""
Run this first to establish HIGH ENERGY BASELINE for Jenkins/Splunk monitoring
"""
import subprocess
import time
import psutil
import os

print("🚨 HIGH ENERGY BASELINE RUN - Monitor CPU/Memory in Jenkins/Splunk")
print("Stages: Install → Test → App Start")

# Stage 1: Wasteful pip install (no cache)
start_time = time.time()
subprocess.run(["python3", "-m", "venv", "venv"], check=True)
subprocess.run(["venv/bin/pip", "install", "-r", "requirements.txt"], check=True)
pip_time = time.time() - start_time
cpu_pct = psutil.cpu_percent(interval=1)
mem_mb = psutil.virtual_memory().used / 1024**2
print(f"📦 Pip install: {pip_time:.1f}s, CPU: {cpu_pct}%, Mem: {mem_mb:.0f}MB")

# Stage 2: Wasteful pytest (sequential, slow)
start_time = time.time()
result = subprocess.run(["venv/bin/pytest", "tests/", "-v", "--runslow"], 
                       capture_output=True, text=True)
test_time = time.time() - start_time
print(f"🧪 Tests: {test_time:.1f}s - {result.returncode}")
print("STDOUT:", result.stdout[-200:])
print("High energy markers: fib(35), cpu_waste(), time.sleep()")

# Stage 3: Start app (runs forever for monitoring)
print("\n🌡️ Starting wasteful Flask app on port 5000...")
os.system("venv/bin/python app.py &")
print("✅ Baseline complete - monitor Jenkins/Splunk for ~30-60s high CPU/memory")
