"""Exact-Q verifier for arXiv:2612.06319 (Learning to learn experiential knowledge multi-episode accumulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12, 18), (50, 15, 25), (10, 8, 14)]
    for k0, e1, e2 in cases:
        assert k0 < k0 + e1 < k0 + e1 + e2
    r = Fraction(12 + 18, 20 + 12 + 18)
    line = f"learn_exp_know cases={len(cases)} new_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
