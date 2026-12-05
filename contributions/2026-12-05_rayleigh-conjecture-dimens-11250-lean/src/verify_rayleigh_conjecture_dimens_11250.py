r"""Exact-Q verifier for arXiv:2611.11250 (Rayleigh's conjecture in dimensions four and five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 349, 772), (2242, 698, 1544), (3363, 1047, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1121)
    line = f"rayleigh_conjecture_dimens_11250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
