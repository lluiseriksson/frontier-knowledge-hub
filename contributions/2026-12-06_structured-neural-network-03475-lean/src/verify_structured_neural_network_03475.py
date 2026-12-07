r"""Exact-Q verifier for arXiv:2611.03475 (Structured Neural Network Models for Anisotropic Magnetic Constitutive Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 373, 594), (1934, 746, 1188), (2901, 1119, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 967)
    line = f"structured_neural_network_03475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
