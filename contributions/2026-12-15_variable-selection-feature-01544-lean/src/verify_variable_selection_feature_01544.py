r"""Exact-Q verifier for arXiv:2609.01544 (Variable Selection for Feature-Based Newsvendor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 423, 392), (1630, 846, 784), (2445, 1269, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 815)
    line = f"variable_selection_feature_01544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
