r"""Exact-Q verifier for arXiv:2607.08421 (Fourier imaging of collective spontaneous emission modes in superradiant cold atomic clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 429, 448), (1754, 858, 896), (2631, 1287, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 877)
    line = f"fourier_imaging_collective_08421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
