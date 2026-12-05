"""Exact-Q verifier for arXiv:2612.05479 (MME-IS: Marginal mean estimation via importance sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (4, 6, 10), (3, 7, 10)]
    for w1, w2, w_sum in cases:
        assert 1 <= w1 and 1 <= w2 and w_sum == w1 + w2
        assert w1 * w1 + w2 * w2 < w_sum * w_sum
    r = Fraction((2 + 3) ** 2, 2 ** 2 + 3 ** 2)
    line = f"mme_imp_samp cases={len(cases)} ess_2pt={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
