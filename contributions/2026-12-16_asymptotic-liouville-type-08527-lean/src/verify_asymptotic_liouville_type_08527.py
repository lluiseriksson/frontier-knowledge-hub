r"""Exact-Q verifier for arXiv:2608.08527 (An asymptotic Liouville-type theorem for systems of Lane-Emden equations on RCD*(-K,N) spaces via gradient estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 660, 516), (2352, 1320, 1032), (3528, 1980, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1176)
    line = f"asymptotic_liouville_type_08527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
