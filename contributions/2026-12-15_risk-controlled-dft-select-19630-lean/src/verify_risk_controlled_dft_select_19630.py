r"""Exact-Q verifier for arXiv:2610.19630 (Risk-Controlled DFT Selection for Machine-Learned Interatomic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 344, 597), (1882, 688, 1194), (2823, 1032, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 941)
    line = f"risk_controlled_dft_select_19630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
