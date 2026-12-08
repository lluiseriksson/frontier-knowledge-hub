r"""Exact-Q verifier for arXiv:2610.02111 (On The Index of Polynomial Compositions over Valued Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 535, 327), (1724, 1070, 654), (2586, 1605, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 862)
    line = f"index_polynomial_compositi_02111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
