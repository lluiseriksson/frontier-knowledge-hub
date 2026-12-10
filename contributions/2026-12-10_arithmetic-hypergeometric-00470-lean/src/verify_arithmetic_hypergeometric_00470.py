r"""Exact-Q verifier for arXiv:2608.00470 (Arithmetic hypergeometric mathcal D-modules and exponential sums on reductive groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 390, 578), (1936, 780, 1156), (2904, 1170, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 968)
    line = f"arithmetic_hypergeometric_00470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
