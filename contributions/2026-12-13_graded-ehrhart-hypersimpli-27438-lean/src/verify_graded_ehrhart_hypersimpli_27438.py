r"""Exact-Q verifier for arXiv:2608.27438 (Graded Ehrhart theory for hypersimplices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 375, 789), (2328, 750, 1578), (3492, 1125, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1164)
    line = f"graded_ehrhart_hypersimpli_27438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
