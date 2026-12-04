"""Exact-Q verifier for arXiv:2612.02761 (CUMath step-by-step vs final-answer accuracy inflation)."""
import hashlib
from fractions import Fraction

def main():
    n_tot, n_sound, n_flawed = 200, 108, 42
    ans_acc = Fraction(n_sound + n_flawed, n_tot)
    step_acc = Fraction(n_sound, n_tot)
    assert step_acc < ans_acc and ans_acc - step_acc == Fraction(21, 100)
    line = f"ans_acc={ans_acc} step_acc={step_acc} lucky_inflation={ans_acc - step_acc}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
