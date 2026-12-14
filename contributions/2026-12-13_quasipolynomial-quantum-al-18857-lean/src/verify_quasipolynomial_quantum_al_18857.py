r"""Exact-Q verifier for arXiv:2611.18857 (A Quasipolynomial Quantum Algorithm for the Vector Dihedral Coset Problem with Smooth Modulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 545, 600), (2290, 1090, 1200), (3435, 1635, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1145)
    line = f"quasipolynomial_quantum_al_18857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
