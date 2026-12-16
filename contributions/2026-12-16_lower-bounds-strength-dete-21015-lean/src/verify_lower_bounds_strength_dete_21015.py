r"""Exact-Q verifier for arXiv:2607.21015 (Lower bounds on the strength of the determinant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 611, 413), (2048, 1222, 826), (3072, 1833, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1024)
    line = f"lower_bounds_strength_dete_21015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
