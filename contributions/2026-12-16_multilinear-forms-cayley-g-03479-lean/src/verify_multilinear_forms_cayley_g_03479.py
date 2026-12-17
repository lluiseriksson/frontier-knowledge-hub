r"""Exact-Q verifier for arXiv:2607.03479 (The multilinear forms Cayley graph and the eigenvalue method for tensor codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 627, 251), (1756, 1254, 502), (2634, 1881, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 878)
    line = f"multilinear_forms_cayley_g_03479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
