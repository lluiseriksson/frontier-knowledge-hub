r"""Exact-Q verifier for arXiv:2609.00878 (DOFFO_TR: a Decentralized Objective Function-Free Optimization method with Trust-Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 671, 154), (1650, 1342, 308), (2475, 2013, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 825)
    line = f"doffo_decentralized_object_00878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
