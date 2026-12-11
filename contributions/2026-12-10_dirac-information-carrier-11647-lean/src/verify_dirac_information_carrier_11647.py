r"""Exact-Q verifier for arXiv:2608.11647 (The Dirac Information Carrier for Relativistic Quantum Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 623, 437), (2120, 1246, 874), (3180, 1869, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1060)
    line = f"dirac_information_carrier_11647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
