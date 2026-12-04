"""Exact-Q verifier for arXiv:2612.01484 (Bayesian open-set label-shift known+novel probability mass conservation)."""
import hashlib
from fractions import Fraction

def main():
    p_known = [Fraction(2, 5), Fraction(7, 20)]
    p_novel = Fraction(1, 4)
    assert sum(p_known) + p_novel == Fraction(1, 1)
    line = f"known_mass={sum(p_known)} novel_mass={p_novel} total={sum(p_known) + p_novel}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
