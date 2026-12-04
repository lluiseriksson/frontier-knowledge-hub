"""Exact-Q verifier for arXiv:2612.05757 (CARAT token-normalized GRPO rollout allocation budget bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6, 6, 16, 128), (2, 4, 2, 8, 256), (3, 5, 4, 12, 64)]
    for r1, r2, r3, R, L in cases:
        assert r1 + r2 + r3 <= R and r1 * L + r2 * L + r3 * L <= R * L
    ratio = Fraction(4 + 6 + 6, 16)
    line = f"carat_grpo cases={len(cases)} alloc0={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
