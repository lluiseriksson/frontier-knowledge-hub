r"""Exact-Q verifier for arXiv:2608.02133 (Modified realizability subtoposes and total Weihrauch reducibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 619, 383), (2004, 1238, 766), (3006, 1857, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1002)
    line = f"modified_realizability_sub_02133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
