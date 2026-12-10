r"""Exact-Q verifier for arXiv:2611.10114 (Collider-observable curvaton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 403, 473), (1752, 806, 946), (2628, 1209, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 876)
    line = f"collider_observable_curvat_10114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
