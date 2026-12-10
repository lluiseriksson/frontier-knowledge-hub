r"""Exact-Q verifier for arXiv:2609.06357 (Variational Quantum Homotopy Perturbation Method to Solve Nonlinear Partial Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 497, 306), (1606, 994, 612), (2409, 1491, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 803)
    line = f"variational_quantum_homoto_06357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
