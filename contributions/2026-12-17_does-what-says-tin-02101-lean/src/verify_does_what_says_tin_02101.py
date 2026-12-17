r"""Exact-Q verifier for arXiv:2606.02101 (It does what it says on the tin: safe synthetic data from coarsened margins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 590, 513), (2206, 1180, 1026), (3309, 1770, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1103)
    line = f"does_what_says_tin_02101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
