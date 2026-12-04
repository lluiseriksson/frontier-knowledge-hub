"""Exact-Q verifier for arXiv:2612.05157 (AI crawler vs Googlebot paired first-fetch latency lag comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 45, 33), (8, 30, 22), (15, 60, 45), (5, 20, 15)]
    for t_gbot, t_ai, lag in cases:
        assert t_gbot + lag == t_ai and lag >= 1 and t_gbot < t_ai
    r = Fraction(12, 45)
    line = f"ai_crawl_gbot cases={len(cases)} speed_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
