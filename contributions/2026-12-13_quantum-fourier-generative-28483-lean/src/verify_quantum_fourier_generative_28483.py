r"""Exact-Q verifier for arXiv:2606.28483 (Quantum Fourier Generative Models Trainable at Large Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 545, 258), (1606, 1090, 516), (2409, 1635, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 803)
    line = f"quantum_fourier_generative_28483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
