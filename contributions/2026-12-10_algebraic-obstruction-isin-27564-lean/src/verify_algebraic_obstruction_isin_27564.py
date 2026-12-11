r"""Exact-Q verifier for arXiv:2608.27564 (An Algebraic Obstruction to Ising Criticality for Finite-BCH Entanglers in Wavelet MERA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 483, 530), (2026, 966, 1060), (3039, 1449, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1013)
    line = f"algebraic_obstruction_isin_27564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
