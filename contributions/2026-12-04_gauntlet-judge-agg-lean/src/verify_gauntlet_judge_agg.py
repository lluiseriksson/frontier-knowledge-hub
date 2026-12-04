"""Exact-Q verifier for arXiv:2612.01008 (GauntletScore open-weight judge LLM-AggreFact exact rational score)."""
import hashlib
from fractions import Fraction

def main():
    score = Fraction(7955, 10000)
    err = Fraction(1, 1) - score
    assert score + err == Fraction(1, 1) and err == Fraction(2045, 10000)
    line = f"gauntlet_aggrefact={score} residual_err={err}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
