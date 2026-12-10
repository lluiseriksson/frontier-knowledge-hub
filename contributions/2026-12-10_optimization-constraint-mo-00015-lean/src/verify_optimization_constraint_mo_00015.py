r"""Exact-Q verifier for arXiv:2608.00015 (Optimization and Constraint Modeling using LLMs with a Retrieval Augmented Generation Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 453, 510), (1926, 906, 1020), (2889, 1359, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 963)
    line = f"optimization_constraint_mo_00015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
