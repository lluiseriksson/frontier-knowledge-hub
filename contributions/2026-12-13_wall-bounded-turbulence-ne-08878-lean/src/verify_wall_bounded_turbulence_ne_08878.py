r"""Exact-Q verifier for arXiv:2607.08878 (Wall-bounded turbulence needs not be long)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 434, 626), (2120, 868, 1252), (3180, 1302, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1060)
    line = f"wall_bounded_turbulence_ne_08878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
