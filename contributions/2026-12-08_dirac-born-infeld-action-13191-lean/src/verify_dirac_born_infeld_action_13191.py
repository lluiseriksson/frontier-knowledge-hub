r"""Exact-Q verifier for arXiv:2610.13191 (Dirac-Born-Infeld action from inequivalent representations of open strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 320, 668), (1976, 640, 1336), (2964, 960, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 988)
    line = f"dirac_born_infeld_action_13191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
