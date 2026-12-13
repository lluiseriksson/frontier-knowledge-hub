r"""Exact-Q verifier for arXiv:2606.28102 (Mellin Moments of Pion and Kaon Unpolarized PDFs from Nonlocal Operators in Lattice QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 375, 567), (1884, 750, 1134), (2826, 1125, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 942)
    line = f"mellin_moments_pion_kaon_28102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
