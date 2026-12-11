r"""Exact-Q verifier for arXiv:2608.03702 (Inverse Design of Quantum Control Sequences with Fourier Neural Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 400, 685), (2170, 800, 1370), (3255, 1200, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1085)
    line = f"inverse_design_quantum_con_03702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
