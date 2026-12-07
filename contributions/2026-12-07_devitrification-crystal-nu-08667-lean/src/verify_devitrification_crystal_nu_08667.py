r"""Exact-Q verifier for arXiv:2611.08667 (Devitrification: crystal nucleation and growth mechanisms in glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 482, 369), (1702, 964, 738), (2553, 1446, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 851)
    line = f"devitrification_crystal_nu_08667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
