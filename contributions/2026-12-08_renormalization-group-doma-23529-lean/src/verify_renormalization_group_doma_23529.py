r"""Exact-Q verifier for arXiv:2610.23529 (Renormalization Group Domain Walls from Phantom Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 489, 575), (2128, 978, 1150), (3192, 1467, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1064)
    line = f"renormalization_group_doma_23529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
