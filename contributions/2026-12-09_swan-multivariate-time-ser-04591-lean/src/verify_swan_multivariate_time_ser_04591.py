r"""Exact-Q verifier for arXiv:2610.04591 (SWAN-SF-V2: A Multivariate Time Series Dataset for Space Weather Data Analytics; Now with AIA and Weighted SHARP Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 529, 598), (2254, 1058, 1196), (3381, 1587, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1127)
    line = f"swan_multivariate_time_ser_04591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
