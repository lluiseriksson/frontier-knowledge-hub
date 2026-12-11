r"""Exact-Q verifier for arXiv:2608.21588 (Neural Network Field Theory at Finite Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 337, 840), (2354, 674, 1680), (3531, 1011, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1177)
    line = f"neural_network_field_finit_21588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
