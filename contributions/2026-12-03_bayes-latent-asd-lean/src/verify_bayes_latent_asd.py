"""Exact-Q verifier for arXiv:2612.04271 (Bayesian latent score ASD log-odds additivity)."""
import hashlib
from fractions import Fraction

def main():
    l0 = Fraction(-1, 2)
    llrs = [Fraction(3, 5), Fraction(4, 5), Fraction(1, 2)]
    l_post = l0 + sum(llrs)
    assert l_post == Fraction(7, 5) > 0
    line = f"l0={l0} l_post={l_post}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
