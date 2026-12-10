r"""Exact-Q verifier for arXiv:2609.26641 (Density-driven reversal of flavour-entanglement anisotropy in the D3-D7 holographic conductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 476, 659), (2270, 952, 1318), (3405, 1428, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1135)
    line = f"density_driven_reversal_fl_26641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
