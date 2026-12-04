"""Exact-Q verifier for arXiv:2612.03343 (HydraFlow 5'UTR target-vs-naturalness Pareto scalarization)."""
import hashlib
from fractions import Fraction

def main():
    # Candidate A: high target activity (9/10), low naturalness (2/10)
    # Candidate B: solid target activity (8/10), high naturalness (9/10)
    aA, nA = Fraction(9, 10), Fraction(2, 10)
    aB, nB = Fraction(8, 10), Fraction(9, 10)
    lam = Fraction(1, 2)
    jA, jB = aA + lam * nA, aB + lam * nB
    assert jB > jA
    line = f"J_A={jA} J_B={jB} natural_guided_wins=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
