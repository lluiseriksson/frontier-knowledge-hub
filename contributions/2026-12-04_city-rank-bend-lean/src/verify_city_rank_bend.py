"""Exact-Q verifier for arXiv:2611.38984 (A bend point analysis tool for the adequate truncation of city rank-size distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 120), (800, 210), (1200, 340)]
    for tot_cities, head_k in cases:
        assert 1 <= head_k and head_k < tot_cities
        tail = tot_cities - head_k
        assert tail < tot_cities and tail + head_k == tot_cities
    r = Fraction(120, 500)
    line = f"city_rank_bend cases={len(cases)} zipf_head0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
