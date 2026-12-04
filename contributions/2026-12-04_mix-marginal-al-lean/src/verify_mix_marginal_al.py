"""Exact-Q verifier for arXiv:2612.01381 (Self-consistent mixture marginals active-learning probability sum)."""
import hashlib
from fractions import Fraction

def main():
    p_comp = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    q_y = [Fraction(4, 5), Fraction(1, 2), Fraction(1, 5)]
    marg = sum(p * q for p, q in zip(p_comp, q_y))
    assert sum(p_comp) == Fraction(1, 1) and marg == Fraction(3, 5)
    line = f"mix_weight_sum={sum(p_comp)} marginal_prob={marg}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
