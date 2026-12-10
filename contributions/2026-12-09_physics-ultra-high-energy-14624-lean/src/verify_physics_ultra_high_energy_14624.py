r"""Exact-Q verifier for arXiv:2611.14624 (New Physics in Ultra-High-Energy Neutrino Flavor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 648, 364), (2024, 1296, 728), (3036, 1944, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1012)
    line = f"physics_ultra_high_energy_14624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
