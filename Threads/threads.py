# Basic threads
import threading
import time


def io_task(worker_id: int, duration: float) -> None:
    print(f"Worker {worker_id} starting ({duration:.2f}s)")
    time.sleep(duration)
    print(f"Worker {worker_id} completed")


threads = [
    threading.Thread(target=io_task, args=(1, 0.30)),
    threading.Thread(target=io_task, args=(2, 0.15)),
    threading.Thread(target=io_task, args=(3, 0.25)),
]

for t in threads:
    t.start()
for t in threads:
    t.join()



#Race Condition vs. Lock

import threading

increments_per_thread = 50_000
num_threads = 4
unsafe_counter = 0


def unsafe_increment() -> None:
    global unsafe_counter
    for _ in range(increments_per_thread):
        current = unsafe_counter
        unsafe_counter = current + 1


unsafe_threads = [threading.Thread(target=unsafe_increment) for _ in range(num_threads)]
for t in unsafe_threads:
    t.start()
for t in unsafe_threads:
    t.join()

print("Unsafe:", unsafe_counter)

safe_counter = 0
counter_lock = threading.Lock()


def safe_increment() -> None:
    global safe_counter
    for _ in range(increments_per_thread):
        with counter_lock:
            safe_counter += 1


safe_threads = [threading.Thread(target=safe_increment) for _ in range(num_threads)]
for t in safe_threads:
    t.start()
for t in safe_threads:
    t.join()

print("Safe:", safe_counter)

#ThreadPoolExecutor
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def simulated_request(req_id: int) -> str:
    time.sleep(0.10 * (req_id % 3 + 1))
    if req_id == 3:
        raise ValueError(f"Failure on request #{req_id}")
    return f"Request #{req_id} OK"


with ThreadPoolExecutor(max_workers=3) as pool:
    futures = {pool.submit(simulated_request, i): i for i in range(1, 6)}
    for future in as_completed(futures):
        req_id = futures[future]
        try:
            print(future.result())
        except Exception as exc:
            print(f"Request #{req_id} error: {exc}")


#Ordered Locks (Deadlock Prevention)
import threading
import time

lock_a = threading.Lock()
lock_b = threading.Lock()


def worker(name: str) -> None:
    with lock_a:
        time.sleep(0.02)
        with lock_b:
            print(f"{name} acquired both locks")


t1 = threading.Thread(target=worker, args=("Thread-A",))
t2 = threading.Thread(target=worker, args=("Thread-B",))
t1.start()
t2.start()
t1.join()
t2.join()

