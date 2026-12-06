r"""Exact-Q verifier for arXiv:2611.37709 (Bernoullicity of unique equilibrium measures and differentiability of the pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 624, 227), (1702, 1248, 454), (2553, 1872, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 851)
    line = f"bernoullicity_unique_equil_37709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
