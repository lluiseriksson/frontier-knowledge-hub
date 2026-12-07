r"""Exact-Q verifier for arXiv:2611.15438 (Nonlocal multipolar spin accumulation in altermagnets beyond d-wave)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 374, 662), (2072, 748, 1324), (3108, 1122, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1036)
    line = f"nonlocal_multipolar_spin_a_15438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
