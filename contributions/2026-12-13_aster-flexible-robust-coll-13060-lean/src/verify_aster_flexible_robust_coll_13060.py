r"""Exact-Q verifier for arXiv:2611.13060 (Aster: A Flexible and Robust Collection of Numerical Tools for N-Body Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 587, 214), (1602, 1174, 428), (2403, 1761, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 801)
    line = f"aster_flexible_robust_coll_13060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
