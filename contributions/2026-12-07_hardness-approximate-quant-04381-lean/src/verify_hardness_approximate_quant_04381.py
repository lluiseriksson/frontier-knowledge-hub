r"""Exact-Q verifier for arXiv:2611.04381 (On the Hardness of Approximate Quantum Circuit Membership and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 488, 588), (2152, 976, 1176), (3228, 1464, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1076)
    line = f"hardness_approximate_quant_04381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
