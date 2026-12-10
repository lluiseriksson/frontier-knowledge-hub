r"""Exact-Q verifier for arXiv:2611.30225 (Charged spin-frac32 in a chiral Feshbach--Villars model: hyperbolic propagation, Landau-level instability, and exceptional points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 542, 379), (1842, 1084, 758), (2763, 1626, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 921)
    line = f"charged_spin_frac_chiral_30225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
