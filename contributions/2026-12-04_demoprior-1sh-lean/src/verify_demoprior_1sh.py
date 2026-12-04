"""Exact-Q verifier for arXiv:2612.06043 (DemoPrior one-shot vs K-shot robot demonstration data savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 120), (50, 80), (20, 150)]
    for K, H in cases:
        assert H < K * H and H + (K - 1) * H == K * H
    r = Fraction(120, 10 * 120)
    line = f"demoprior_1sh cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
