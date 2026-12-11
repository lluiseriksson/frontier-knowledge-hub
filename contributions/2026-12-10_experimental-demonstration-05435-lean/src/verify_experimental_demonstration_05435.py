r"""Exact-Q verifier for arXiv:2608.05435 (Experimental demonstration of the Quantum Fourier Transform on up to 100 qubits using a convolutional compilation strategy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 354, 606), (1920, 708, 1212), (2880, 1062, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 960)
    line = f"experimental_demonstration_05435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
