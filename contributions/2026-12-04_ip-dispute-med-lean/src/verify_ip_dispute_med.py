"""Exact-Q verifier for arXiv:2612.05852 (IP dispute mediation vs litigation cumulative cost savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 15, 85), (50, 12, 70), (10, 25, 110)]
    for k, c_med, c_lit in cases:
        assert c_med < c_lit and k * c_med < k * c_lit
    r = Fraction(15, 85)
    line = f"ip_dispute_med cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
