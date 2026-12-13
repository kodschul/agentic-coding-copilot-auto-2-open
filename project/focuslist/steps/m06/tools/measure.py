"""Misst Antwortzeit und Größe einer Seite.

Aufruf: python tools/measure.py [Adresse]
"""
import statistics
import sys
import time
from urllib.request import urlopen

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000/"
RUNS = 5


def main():
    times, size = [], 0
    for _ in range(RUNS):
        start = time.perf_counter()
        with urlopen(URL, timeout=60) as response:
            size = len(response.read())
        times.append((time.perf_counter() - start) * 1000)
    print(f"{URL}")
    print(f"Antwortzeit: {statistics.median(times):.0f} ms (Median aus {RUNS} Aufrufen)")
    print(f"Größe:       {size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
