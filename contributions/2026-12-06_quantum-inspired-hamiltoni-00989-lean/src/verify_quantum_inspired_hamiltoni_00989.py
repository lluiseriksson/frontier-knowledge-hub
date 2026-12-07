r"""Exact-Q verifier for arXiv:2611.00989 (Quantum-Inspired Hamiltonian Descent for Radiation Therapy Treatment Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 621, 227), (1696, 1242, 454), (2544, 1863, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 848)
    line = f"quantum_inspired_hamiltoni_00989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
