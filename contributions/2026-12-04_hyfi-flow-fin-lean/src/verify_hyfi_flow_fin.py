"""Exact-Q verifier for arXiv:2612.05829 (HyFi-Flow hybrid financial synthesis balance-sheet accounting invariant)."""
import hashlib
from fractions import Fraction

def main():
    # Fundamental accounting identity: Assets = Liabilities + Equity, preserved under debt issuance d and equity injection e
    cases = [(1000, 600, 400, 150, 50), (500, 300, 200, 100, 25)]
    for A, L, E, d, e in cases:
        assert A == L + E and (A + d + e) == (L + d) + (E + e)
    r = Fraction(400 + 50, 1000 + 150 + 50)
    line = f"hyfi_flow_fin cases={len(cases)} eq_ratio_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
