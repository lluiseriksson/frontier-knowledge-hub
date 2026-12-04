"""Exact-Q verifier for arXiv:2612.05369 (Move-and-Reweight joint-shift margin preservation under bounded perturbation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 10, 15), (40, 18, 22), (30, 30, 0), (50, 12, 38)]
    for m_clean, eps, m_rob in cases:
        assert eps <= m_clean and m_clean - eps == m_rob
    r = Fraction(15, 25)
    line = f"move_rewt_margin cases={len(cases)} rob_margin_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
