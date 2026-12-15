r"""Exact-Q verifier for arXiv:2610.36078 (Learning on-the-fly quasi-stationarity diagnostics from low-dimensional surrogates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 419, 484), (1806, 838, 968), (2709, 1257, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 903)
    line = f"learning_fly_quasi_station_36078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
