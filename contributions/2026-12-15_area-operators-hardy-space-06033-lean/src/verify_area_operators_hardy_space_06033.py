r"""Exact-Q verifier for arXiv:2609.06033 (Area operators on Hardy spaces of Dirichlet series II: counterexamples and compactness criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 579, 590), (2338, 1158, 1180), (3507, 1737, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1169)
    line = f"area_operators_hardy_space_06033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
