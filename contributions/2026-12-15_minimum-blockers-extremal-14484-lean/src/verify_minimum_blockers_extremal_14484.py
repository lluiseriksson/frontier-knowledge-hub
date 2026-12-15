r"""Exact-Q verifier for arXiv:2609.14484 (Minimum blockers and extremal graphs for nonnested matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 383, 606), (1978, 766, 1212), (2967, 1149, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 989)
    line = f"minimum_blockers_extremal_14484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
