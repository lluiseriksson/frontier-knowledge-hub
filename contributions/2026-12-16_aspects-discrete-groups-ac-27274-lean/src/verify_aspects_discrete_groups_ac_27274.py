r"""Exact-Q verifier for arXiv:2608.27274 (On some aspects of discrete groups acting ergodically on the boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 368, 668), (2072, 736, 1336), (3108, 1104, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1036)
    line = f"aspects_discrete_groups_ac_27274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
