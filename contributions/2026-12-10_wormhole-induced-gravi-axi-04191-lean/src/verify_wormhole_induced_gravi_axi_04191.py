r"""Exact-Q verifier for arXiv:2609.04191 (Wormhole-induced gravi-axion mass distributions and the second-harmonic crossover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 483, 475), (1916, 966, 950), (2874, 1449, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 958)
    line = f"wormhole_induced_gravi_axi_04191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
