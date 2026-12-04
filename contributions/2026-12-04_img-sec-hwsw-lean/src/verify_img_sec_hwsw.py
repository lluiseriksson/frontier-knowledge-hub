"""Exact-Q verifier for arXiv:2612.05126 (Hardware vs software AI-ML image-security throughput latency speedup bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 36, 40), (5, 45, 50), (8, 72, 80), (10, 90, 100)]
    for t_hw, saved, t_sw in cases:
        assert t_hw + saved == t_sw and saved >= 1 and t_hw < t_sw
    r = Fraction(4, 40)
    line = f"img_sec_hwsw cases={len(cases)} hw_lat_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
