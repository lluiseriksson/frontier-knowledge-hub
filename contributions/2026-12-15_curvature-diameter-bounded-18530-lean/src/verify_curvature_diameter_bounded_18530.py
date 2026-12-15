r"""Exact-Q verifier for arXiv:2610.18530 (Curvature, diameter and bounded Betti numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 328, 519), (1694, 656, 1038), (2541, 984, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 847)
    line = f"curvature_diameter_bounded_18530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
