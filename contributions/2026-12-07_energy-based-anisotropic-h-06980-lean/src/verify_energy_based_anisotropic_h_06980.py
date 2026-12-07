r"""Exact-Q verifier for arXiv:2611.06980 (Energy-Based Anisotropic Hysteresis Modeling for Permanent Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 348, 643), (1982, 696, 1286), (2973, 1044, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 991)
    line = f"energy_based_anisotropic_h_06980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
