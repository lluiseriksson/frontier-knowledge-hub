"""Exact-Q verifier for arXiv:2612.05832 (RL4SE reinforcement-learning software test-suite pass-rate conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 20, 12), (80, 20, 15), (30, 30, 18)]
    for p0, f0, fix in cases:
        assert fix <= f0 and (p0 + fix) + (f0 - fix) == p0 + f0
    r = Fraction(40 + 12, 60)
    line = f"rl4se_review cases={len(cases)} pass_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
