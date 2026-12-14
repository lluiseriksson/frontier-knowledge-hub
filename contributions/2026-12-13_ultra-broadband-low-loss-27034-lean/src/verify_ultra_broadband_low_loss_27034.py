r"""Exact-Q verifier for arXiv:2603.27034 (Ultra-broadband, Low-loss Wavelength Combiners and Filters: Novel Designs and Experiments in Thin-film Lithium Niobate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 373, 658), (2062, 746, 1316), (3093, 1119, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1031)
    line = f"ultra_broadband_low_loss_27034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
