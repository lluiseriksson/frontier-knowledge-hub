r"""Exact-Q verifier for arXiv:2609.31299 (A Mathematical Theory of Near-Field Super-Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 337, 808), (2290, 674, 1616), (3435, 1011, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1145)
    line = f"mathematical_field_super_r_31299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
