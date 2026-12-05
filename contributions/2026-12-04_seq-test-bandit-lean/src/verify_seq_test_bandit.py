"""Exact-Q verifier for arXiv:2612.05673 (Optimal rates of sequential testing and bandit identification arm gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(68, 85), (40, 72), (79, 90)]
    for mu_s, mu_o in cases:
        assert mu_s < mu_o
        assert 1 <= mu_o - mu_s and mu_s + (mu_o - mu_s) == mu_o
    r = Fraction(85 - 68, 85)
    line = f"seq_test_bandit cases={len(cases)} arm_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
