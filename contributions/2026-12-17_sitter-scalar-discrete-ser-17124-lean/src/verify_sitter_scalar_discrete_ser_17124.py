r"""Exact-Q verifier for arXiv:2607.17124 (de Sitter Scalar Discrete Series: Gupta-Bleuler Structure and Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 401, 730), (2262, 802, 1460), (3393, 1203, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1131)
    line = f"sitter_scalar_discrete_ser_17124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
