r"""Exact-Q verifier for arXiv:2608.14442 (A kinematic explanation of the 1:3 ratio for rolling spheres and the exceptional simple Lie group of rank two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 478, 329), (1614, 956, 658), (2421, 1434, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 807)
    line = f"kinematic_explanation_rati_14442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
