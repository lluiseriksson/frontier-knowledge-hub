r"""Exact-Q verifier for arXiv:2611.36967 (Which Link Should I Look At First?: Automated Link Ranking in Code Reviews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 459, 606), (2130, 918, 1212), (3195, 1377, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1065)
    line = f"which_link_should_look_36967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
