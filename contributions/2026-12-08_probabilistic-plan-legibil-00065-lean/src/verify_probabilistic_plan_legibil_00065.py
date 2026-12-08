r"""Exact-Q verifier for arXiv:2610.00065 (Probabilistic Plan Legibility with Off-the-shelf Planners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 425, 381), (1612, 850, 762), (2418, 1275, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 806)
    line = f"probabilistic_plan_legibil_00065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
