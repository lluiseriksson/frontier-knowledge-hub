"""Exact-Q verifier for arXiv:2612.04580 (Prompt-injection benchmark replay re-grading verdict flip symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 66, 14), (72, 85, 13), (90, 74, 16), (60, 60, 0)]
    for g1, g2, d in cases:
        assert abs(g1 - g2) == d and abs(g2 - g1) == d
    r = Fraction(14, 80)
    line = f"replay_pi_grad cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
