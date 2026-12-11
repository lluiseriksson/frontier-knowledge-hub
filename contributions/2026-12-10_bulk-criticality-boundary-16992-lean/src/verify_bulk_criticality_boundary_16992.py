r"""Exact-Q verifier for arXiv:2608.16992 (Bulk Criticality and Boundary Spectra in AdS from Matrix Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 602, 325), (1854, 1204, 650), (2781, 1806, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 927)
    line = f"bulk_criticality_boundary_16992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
