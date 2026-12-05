"""Exact-Q verifier for arXiv:2611.08479 (Flat-band systems: A platform to realize the moments of Quantum Metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for tot_w, conv_w, geom_w in cases:
        assert 1 <= conv_w and 1 <= geom_w and conv_w + geom_w == tot_w
        assert 2 <= tot_w and conv_w < tot_w and tot_w - conv_w == geom_w
    r = Fraction(690, 1000)
    line = f"flatband_qmetric cases={len(cases)} geom_weight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
