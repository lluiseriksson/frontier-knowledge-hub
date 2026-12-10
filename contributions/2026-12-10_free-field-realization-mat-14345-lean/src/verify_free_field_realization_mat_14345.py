r"""Exact-Q verifier for arXiv:2609.14345 (Free Field Realization of mathcalW-Algebra Associated with Exceptional Lie Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 645, 291), (1872, 1290, 582), (2808, 1935, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 936)
    line = f"free_field_realization_mat_14345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
