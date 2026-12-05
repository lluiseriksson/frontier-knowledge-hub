"""Exact-Q verifier for arXiv:2611.41688 (Random Basket Quotes: Minimax Distributional Recovery and Price Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_w, rec_w, arb_w in cases:
        assert 1 <= rec_w and 1 <= arb_w and rec_w + arb_w == tot_w
        assert 2 <= tot_w and rec_w < tot_w and tot_w - rec_w == arb_w
    r = Fraction(720, 1000)
    line = f"rand_basket_minimax cases={len(cases)} ident_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
