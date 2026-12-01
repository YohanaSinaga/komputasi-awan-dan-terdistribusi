import time
import urllib.request
import concurrent.futures
import statistics
import argparse

def send_request(url):
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            response.read()
            elapsed = time.perf_counter() - start
            return True, elapsed
    except Exception:
        elapsed = time.perf_counter() - start
        return False, elapsed

def run_test(url, total_requests, concurrency):
    print(f"\n=== Benchmark: {total_requests} request | concurrency {concurrency} ===")

    results = []
    success = 0
    failed = 0

    start_time = time.perf_counter()

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as executor:
        futures = [
            executor.submit(send_request, url)
            for _ in range(total_requests)
        ]

        for future in concurrent.futures.as_completed(futures):
            ok, elapsed = future.result()
            results.append(elapsed)

            if ok:
                success += 1
            else:
                failed += 1

    total_time = time.perf_counter() - start_time

    successful_times = [
        t for t, future_result in zip([], [])
    ]

    # Respons yang berhasil dihitung terpisah
    # untuk statistik latency
    print(f"Total request : {total_requests}")
    print(f"Berhasil     : {success}")
    print(f"Gagal        : {failed}")
    print(f"Waktu total  : {total_time:.2f} detik")

    if results:
        sorted_times = sorted(results)
        avg_latency = statistics.mean(results)
        median_latency = statistics.median(results)
        p95_index = min(int(0.95 * len(sorted_times)), len(sorted_times) - 1)
        p95_latency = sorted_times[p95_index]

        throughput = success / total_time if total_time > 0 else 0

        print(f"Avg latency  : {avg_latency * 1000:.2f} ms")
        print(f"Median       : {median_latency * 1000:.2f} ms")
        print(f"P95 latency  : {p95_latency * 1000:.2f} ms")
        print(f"Throughput   : {throughput:.2f} request/detik")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://localhost:8080")
    args = parser.parse_args()

    print("LOAD TEST NGINX + 3 APP INSTANCE")
    print("Target:", args.url)

    run_test(args.url, total_requests=100, concurrency=10)
    run_test(args.url, total_requests=200, concurrency=50)
    run_test(args.url, total_requests=500, concurrency=100)