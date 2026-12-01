import time
import urllib.request
import concurrent.futures
import statistics
from collections import Counter
import argparse


def send_request(url):
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            body = response.read().decode("utf-8").strip()
            elapsed = time.perf_counter() - start
            return True, body, elapsed

    except Exception as e:
        elapsed = time.perf_counter() - start
        return False, str(e), elapsed


def run_test(url, total_requests, concurrency):
    print(f"\n=== Benchmark: {total_requests} request | concurrency {concurrency} ===")

    instance_counts = Counter()
    successful_times = []
    success = 0
    failed = 0

    start_time = time.perf_counter()

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as executor:
        futures = [
            executor.submit(send_request, url)
            for _ in range(total_requests)
        ]

        for future in concurrent.futures.as_completed(futures):
            ok, result, elapsed = future.result()

            if ok:
                success += 1
                successful_times.append(elapsed)

                # Menghitung instance berdasarkan response server
                instance_counts[result] += 1
            else:
                failed += 1

    total_time = time.perf_counter() - start_time

    print("\n--- DISTRIBUSI REQUEST ---")
    if instance_counts:
        for instance, count in sorted(instance_counts.items()):
            print(f"{instance}: {count} request")
    else:
        print("Tidak ada response berhasil.")

    print("\n--- HASIL PERFORMA ---")
    print(f"Total request : {total_requests}")
    print(f"Berhasil     : {success}")
    print(f"Gagal        : {failed}")
    print(f"Waktu total  : {total_time:.2f} detik")

    if successful_times:
        sorted_times = sorted(successful_times)

        avg_latency = statistics.mean(successful_times)
        median_latency = statistics.median(successful_times)
        p95_index = min(
            int(0.95 * len(sorted_times)),
            len(sorted_times) - 1
        )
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

    print("LOAD TEST NGINX")
    print("Target:", args.url)

    run_test(args.url, total_requests=300, concurrency=30)