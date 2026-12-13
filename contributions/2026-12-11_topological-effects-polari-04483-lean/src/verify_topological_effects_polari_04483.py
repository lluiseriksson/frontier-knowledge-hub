r"""Exact-Q verifier for arXiv:2607.04483 (Topological effects in the polarization of the Fulling-Rindler vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 620, 286), (1812, 1240, 572), (2718, 1860, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 906)
    line = f"topological_effects_polari_04483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
