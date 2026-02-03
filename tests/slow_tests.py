import pytest
import time
import multiprocessing

def cpu_waste():
    """Pure CPU waste for energy baseline"""
    total = 0
    for i in range(10**7):
        total += i**2
    return total

@pytest.mark.parametrize("waste_rounds", [5, 10, 15])
def test_cpu_baseline(waste_rounds):
    """Parameterized wasteful tests"""
    results = []
    for _ in range(waste_rounds):
        results.append(cpu_waste())  # Sequential
        time.sleep(1)
    assert all(r > 0 for r in results)

def test_multiprocess_waste():
    """Spawns processes inefficiently"""
    processes = []
    for i in range(4):  # No pooling
        p = multiprocessing.Process(target=cpu_waste)
        p.start()
        processes.append(p)
        time.sleep(2)  # Staggered starts
    for p in processes:
        p.join()
