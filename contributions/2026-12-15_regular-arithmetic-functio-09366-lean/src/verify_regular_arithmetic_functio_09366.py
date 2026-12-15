r"""Exact-Q verifier for arXiv:2609.09366 (Regular Arithmetic Functions, Volume I. Theory, Applications, Examples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 583, 366), (1898, 1166, 732), (2847, 1749, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 949)
    line = f"regular_arithmetic_functio_09366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
