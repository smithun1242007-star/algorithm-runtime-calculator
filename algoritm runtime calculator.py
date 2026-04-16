import time
import random

# ==========================
# YOUR ALGORITHM (CHANGE THIS)
# ==========================
def algorithm(arr):
    total = 0
    for i in range(len(arr)):
        for j in range(len(arr)):
            total += arr[i] * arr[j]
    return total


# ==========================
# MEASURE RUNTIME FUNCTION
# ==========================
def measure_time(n):
    arr = [random.randint(1, 100) for _ in range(n)]
    
    start = time.perf_counter()
    algorithm(arr)
    end = time.perf_counter()
    
    return end - start


# ==========================
# MAIN PROGRAM
# ==========================
print("Algorithm Runtime Calculator\n")
print("Input Size\tTime (seconds)")
print("-----------------------------")

sizes = [100, 200, 400, 800, 1600]

for n in sizes:
    runtime = measure_time(n)
    print(f"{n}\t\t{runtime:.6f}")    