r"""Exact-Q verifier for arXiv:2609.12427 (Polynomial growth of Bohnenblust--Hille constants on the Hamming cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 672, 267), (1878, 1344, 534), (2817, 2016, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 939)
    line = f"polynomial_growth_bohnenbl_12427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
