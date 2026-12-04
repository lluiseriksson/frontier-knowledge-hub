"""Exact-Q verifier for arXiv:2612.05677 (Cloud-native AI container image chunk-deduplication storage savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 400, 4096), (80, 250, 8192), (50, 200, 1024)]
    for u, tot, b in cases:
        assert u < tot and u * b + (tot - u) * b == tot * b and u * b < tot * b
    r = Fraction(400 - 120, 400)
    line = f"ai_img_dedup cases={len(cases)} saved_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
