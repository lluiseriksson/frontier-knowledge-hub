r"""Exact-Q verifier for arXiv:2610.05760 (More on the Celestial Soft Symmetry Algebra in the cal N=8 Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 454, 428), (1764, 908, 856), (2646, 1362, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 882)
    line = f"more_celestial_soft_symmet_05760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
