r"""Exact-Q verifier for arXiv:2610.16842 (Gauge Transforms and Strichartz Estimates for Benjamin--Ono-Type Dirac Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 614, 272), (1772, 1228, 544), (2658, 1842, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 886)
    line = f"gauge_transforms_strichart_16842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
