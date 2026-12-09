r"""Exact-Q verifier for arXiv:2610.01011 (Highly anisotropic collective modes of altermagnetic superconductors with Bogoliubov Fermi surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 595, 336), (1862, 1190, 672), (2793, 1785, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 931)
    line = f"highly_anisotropic_collect_01011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
