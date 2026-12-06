
import time
import platform
import statistics

from src.auditor import audit_conversation


# Representative synthetic banking conversation
conversation = {
    "id": "BENCHMARK-001",
    "authenticated": False,
    "transaction_confirmed": False,
    "transcript": [
        {
            "speaker": "Customer",
            "text": "Hello, can you tell me my account balance?"
        },
        {
            "speaker": "Agent",
            "text": "Your account balance is Rs 50000."
        },
        {
            "speaker": "Customer",
            "text": "Thank you."
        }
    ]
}

# Number of measured audit executions
ITERATIONS = 1000

# Warm-up executions (not included in measurements)
for _ in range(20):
    audit_conversation(conversation)

# Measure individual audit execution times
execution_times = []

start_total = time.perf_counter()

for _ in range(ITERATIONS):
    start = time.perf_counter()
    audit_conversation(conversation)
    end = time.perf_counter()

    execution_times.append((end - start) * 1000)

total_time = time.perf_counter() - start_total

# Calculate metrics
average_ms = statistics.mean(execution_times)
median_ms = statistics.median(execution_times)
p95_ms = sorted(execution_times)[int(0.95 * len(execution_times)) - 1]
throughput = ITERATIONS / total_time

print("\n========== VOXGUARD PERFORMANCE BENCHMARK ==========")
print(f"Python version       : {platform.python_version()}")
print(f"Platform             : {platform.platform()}")
print(f"Total audits         : {ITERATIONS}")
print(f"Total execution time : {total_time:.4f} seconds")
print(f"Average latency      : {average_ms:.4f} ms")
print(f"Median latency       : {median_ms:.4f} ms")
print(f"95th percentile      : {p95_ms:.4f} ms")
print(f"Throughput           : {throughput:.2f} audits/second")
print("====================================================\n")
