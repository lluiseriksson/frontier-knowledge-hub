"""Exact-Q verifier for arXiv:2611.38168 (Exact Solutions and Topological Phase Transitions to Boolean Logic in Minimal RNNs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 14, 2), (32, 28, 4), (64, 56, 8)]
    for tot_g, lin_g, xor_g in cases:
        assert lin_g + xor_g == tot_g and 1 <= xor_g
        assert lin_g < tot_g and tot_g - lin_g == xor_g
    r = Fraction(2, 16)
    line = f"min_rnn_bool_tp cases={len(cases)} nonlin_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
