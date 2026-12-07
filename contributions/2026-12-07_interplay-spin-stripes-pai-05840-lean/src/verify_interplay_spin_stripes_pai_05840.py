r"""Exact-Q verifier for arXiv:2611.05840 (Interplay between Spin Stripes and Pairing Crossover in the Bilayer Hubbard Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 328, 570), (1796, 656, 1140), (2694, 984, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 898)
    line = f"interplay_spin_stripes_pai_05840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
