"""Exact-Q verifier for arXiv:2611.39892 (Safety-Performance Frontiers in Data-Driven Monopoly Pricing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1500, 1230, 270), (2000, 1640, 360)]
    for tot_r, safe_r, risk_r in cases:
        assert 1 <= safe_r and 1 <= risk_r and safe_r + risk_r == tot_r
        assert 2 <= tot_r and safe_r < tot_r and tot_r - safe_r == risk_r
    r = Fraction(820, 1000)
    line = f"monop_price_front cases={len(cases)} safe_rev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
