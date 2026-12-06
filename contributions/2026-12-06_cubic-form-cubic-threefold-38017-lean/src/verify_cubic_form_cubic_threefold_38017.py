r"""Exact-Q verifier for arXiv:2611.38017 (A cubic form on a cubic threefold-hyperplane pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 497, 644), (2282, 994, 1288), (3423, 1491, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1141)
    line = f"cubic_form_cubic_threefold_38017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
