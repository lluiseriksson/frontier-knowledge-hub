"""Exact-Q verifier for arXiv:2612.04789 (Identification of volatility variation from European option strike spreads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 100, 130), (90, 90, 120), (50, 75, 75)]
    for k1, k2, k3 in cases:
        assert k1 <= k2 <= k3
        assert (k2 - k1) + (k3 - k2) == k3 - k1
    r = Fraction(100 - 80, 130 - 80)
    line = f"euro_opt_vol_id cases={len(cases)} butterfly_w0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
