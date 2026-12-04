"""Exact-Q verifier for arXiv:2612.05176 (SQLConsensus structural-plus-execution agreement convex confidence bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100, 70, 90), (50, 50, 100, 60, 80), (30, 70, 100, 50, 95)]
    for w_s, w_e, w_t, c_s, c_e in cases:
        assert w_s + w_e == w_t and c_s <= c_e
        comb = w_s * c_s + w_e * c_e
        assert w_t * c_s <= comb <= w_t * c_e
    r = Fraction(40 * 70 + 60 * 90, 100)
    line = f"sqlconsensus_cf cases={len(cases)} conf0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
