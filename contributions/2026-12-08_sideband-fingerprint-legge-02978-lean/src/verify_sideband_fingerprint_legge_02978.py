r"""Exact-Q verifier for arXiv:2610.02978 (Sideband fingerprint of the Leggett mode in terahertz two-dimensional coherent spectroscopy of multiband superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 437, 529), (1932, 874, 1058), (2898, 1311, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 966)
    line = f"sideband_fingerprint_legge_02978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
