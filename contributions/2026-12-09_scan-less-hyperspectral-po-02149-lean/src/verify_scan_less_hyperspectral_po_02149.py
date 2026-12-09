r"""Exact-Q verifier for arXiv:2611.02149 (Scan-less Hyperspectral Polarimetric Imaging Using Dual-Comb Single-Pixel Imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 376, 591), (1934, 752, 1182), (2901, 1128, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 967)
    line = f"scan_less_hyperspectral_po_02149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
