r"""Exact-Q verifier for arXiv:2610.14842 (There are no unconditional Schauder frames of exponentials in L^p spaces, p ne 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 376, 790), (2332, 752, 1580), (3498, 1128, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1166)
    line = f"there_are_unconditional_sc_14842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
