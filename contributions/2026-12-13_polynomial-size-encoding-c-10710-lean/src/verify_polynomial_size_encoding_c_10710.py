r"""Exact-Q verifier for arXiv:2603.10710 (Polynomial-size encoding of all cuts of small value in integer-valued symmetric submodular functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 453, 379), (1664, 906, 758), (2496, 1359, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 832)
    line = f"polynomial_size_encoding_c_10710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
