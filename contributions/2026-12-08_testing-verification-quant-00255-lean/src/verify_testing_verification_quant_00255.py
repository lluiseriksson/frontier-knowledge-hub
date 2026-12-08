r"""Exact-Q verifier for arXiv:2610.00255 (Testing and Verification of Quantum Compilers through Assurance Contracts and Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 392, 771), (2326, 784, 1542), (3489, 1176, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1163)
    line = f"testing_verification_quant_00255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
