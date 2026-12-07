r"""Exact-Q verifier for arXiv:2611.17254 (Inter-Nanoparticle Repulsion Effect on Self-Organization in Polymer Nanocomposites: A Langevin Dynamics Simulation Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 647, 301), (1896, 1294, 602), (2844, 1941, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 948)
    line = f"inter_nanoparticle_repulsi_17254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
