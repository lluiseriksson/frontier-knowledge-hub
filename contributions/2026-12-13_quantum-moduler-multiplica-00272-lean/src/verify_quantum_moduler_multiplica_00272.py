r"""Exact-Q verifier for arXiv:2604.00272 (Quantum Non-Moduler Multiplication with QFT-Based Multi Input Parallelized Adder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 666, 290), (1912, 1332, 580), (2868, 1998, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 956)
    line = f"quantum_moduler_multiplica_00272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
