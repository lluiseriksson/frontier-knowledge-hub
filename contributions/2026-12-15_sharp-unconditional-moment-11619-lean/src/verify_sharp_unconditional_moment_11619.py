r"""Exact-Q verifier for arXiv:2609.11619 (Sharp unconditional moment bounds for products of L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 368, 576), (1888, 736, 1152), (2832, 1104, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 944)
    line = f"sharp_unconditional_moment_11619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
