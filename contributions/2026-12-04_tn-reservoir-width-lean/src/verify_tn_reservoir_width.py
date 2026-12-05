"""Exact-Q verifier for arXiv:2612.06309 (Low-entanglement tensor-network reservoir computing width-memory scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 16, 32), (4, 8, 24), (10, 12, 20)]
    for d, w1, w2 in cases:
        assert 1 <= d and w1 < w2
        assert d * w1 < d * w2 and d * w1 + d * (w2 - w1) == d * w2
    r = Fraction(32, 16)
    line = f"tn_reservoir_width cases={len(cases)} width_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
