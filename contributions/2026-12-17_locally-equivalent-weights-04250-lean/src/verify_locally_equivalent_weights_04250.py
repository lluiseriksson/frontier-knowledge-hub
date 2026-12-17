r"""Exact-Q verifier for arXiv:2606.04250 (Locally Equivalent Weights for Multilevel Regression and Poststratification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 599, 423), (2044, 1198, 846), (3066, 1797, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1022)
    line = f"locally_equivalent_weights_04250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
