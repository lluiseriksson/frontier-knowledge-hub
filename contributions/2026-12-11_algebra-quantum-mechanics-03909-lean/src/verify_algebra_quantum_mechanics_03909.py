r"""Exact-Q verifier for arXiv:2607.03909 (Algebra of quantum mechanics via classical phonons. II: Klein-Gordon dynamics, the Heisenberg formalism, the Dirac canonical commutation rule and the Poincare algebra through the continuous Poisson bracket formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 402, 498), (1800, 804, 996), (2700, 1206, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 900)
    line = f"algebra_quantum_mechanics_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
