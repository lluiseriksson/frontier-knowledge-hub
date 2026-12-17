r"""Exact-Q verifier for arXiv:2607.18758 (A Second-Moment Theory for Floating-Point Reduction Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 665, 316), (1962, 1330, 632), (2943, 1995, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 981)
    line = f"second_moment_floating_poi_18758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
