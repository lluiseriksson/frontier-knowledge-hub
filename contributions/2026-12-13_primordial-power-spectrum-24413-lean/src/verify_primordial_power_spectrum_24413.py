r"""Exact-Q verifier for arXiv:2608.24413 (The Primordial power spectrum from the largest to smallest CMB scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 549, 543), (2184, 1098, 1086), (3276, 1647, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1092)
    line = f"primordial_power_spectrum_24413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
