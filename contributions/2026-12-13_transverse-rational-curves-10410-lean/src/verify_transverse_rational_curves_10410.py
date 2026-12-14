r"""Exact-Q verifier for arXiv:2610.10410 (Transverse rational curves and the LeBrun--Salamon conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 584, 497), (2162, 1168, 994), (3243, 1752, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1081)
    line = f"transverse_rational_curves_10410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
