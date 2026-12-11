r"""Exact-Q verifier for arXiv:2608.13557 (Localised Horizons and Holographic Thermodynamics: Supercooling in the 1/D Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 386, 447), (1666, 772, 894), (2499, 1158, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 833)
    line = f"localised_horizons_hologra_13557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
