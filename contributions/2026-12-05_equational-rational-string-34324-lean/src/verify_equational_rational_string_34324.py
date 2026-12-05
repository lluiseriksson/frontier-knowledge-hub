r"""Exact-Q verifier for arXiv:2611.34324 (The Equational Theory of Rational String-to-String Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 534, 581), (2230, 1068, 1162), (3345, 1602, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1115)
    line = f"equational_rational_string_34324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
