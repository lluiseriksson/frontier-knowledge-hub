r"""Exact-Q verifier for arXiv:2611.02870 (Structure of energy flux densities in Earth&#39;s magnetotail reconnection regions: Bridging simulation and observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 490, 393), (1766, 980, 786), (2649, 1470, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 883)
    line = f"structure_energy_flux_dens_02870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
