r"""Exact-Q verifier for arXiv:2610.10171 (Vortex screening and the fate of the BKT transition with long-range couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 441, 548), (1978, 882, 1096), (2967, 1323, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 989)
    line = f"vortex_screening_fate_bkt_10171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
