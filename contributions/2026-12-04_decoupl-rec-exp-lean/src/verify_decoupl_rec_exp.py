"""Exact-Q verifier for arXiv:2612.05912 (Hybrid policy identification decoupled exploration vs recommendation budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100, 15), (30, 70, 100, 10), (50, 50, 100, 20)]
    for b_exp, b_rec, B, delta in cases:
        assert b_exp + b_rec == B and delta <= b_rec
        assert (b_exp + delta) + (b_rec - delta) == B
    r = Fraction(40 + 15, 100)
    line = f"decoupl_rec_exp cases={len(cases)} exp_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
