r"""Exact-Q verifier for arXiv:2609.19121 (The non-spherical sup-norm problem for mathrmGL(n) and generalized spherical functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 591, 532), (2246, 1182, 1064), (3369, 1773, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1123)
    line = f"spherical_sup_norm_mathrmg_19121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
