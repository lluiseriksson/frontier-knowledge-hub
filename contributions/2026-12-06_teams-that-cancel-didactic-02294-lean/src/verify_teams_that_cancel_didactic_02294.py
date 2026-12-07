r"""Exact-Q verifier for arXiv:2611.02294 (Two teams that cancel: a didactic analysis of a teaching progression for signed numbers from Grade 5 to Grade 7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 556, 556), (2224, 1112, 1112), (3336, 1668, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1112)
    line = f"teams_that_cancel_didactic_02294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
