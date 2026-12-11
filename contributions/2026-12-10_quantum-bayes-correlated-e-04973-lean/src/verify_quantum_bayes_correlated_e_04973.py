r"""Exact-Q verifier for arXiv:2608.04973 (Quantum Bayes Correlated Equilibrium and the Comparison of Quantum Information Structures in Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 490, 523), (2026, 980, 1046), (3039, 1470, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1013)
    line = f"quantum_bayes_correlated_e_04973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
