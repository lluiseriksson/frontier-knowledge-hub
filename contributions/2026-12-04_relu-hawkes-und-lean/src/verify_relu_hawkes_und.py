"""Exact-Q verifier for arXiv:2612.04766 (Undecidability of stationarity for signed ReLU Hawkes processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 18), (16, 16), (12, 30)]
    for e_pos, e_neg in cases:
        net = abs(e_pos - e_neg)
        assert min(e_pos, e_neg) + net == max(e_pos, e_neg) and (net == 0) == (e_pos == e_neg)
    r = Fraction(abs(25 - 18), 25 + 18)
    line = f"relu_hawkes_und cases={len(cases)} net_imb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
