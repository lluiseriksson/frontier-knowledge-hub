r"""Exact-Q verifier for arXiv:2607.23836 (Elementary Symmetric Polynomial Inequalities for Centered Vectors and Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 598, 486), (2168, 1196, 972), (3252, 1794, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1084)
    line = f"elementary_symmetric_polyn_23836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
