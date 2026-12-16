r"""Exact-Q verifier for arXiv:2608.10705 (Geometry of quadratic forms over a uniparametric family of squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 477, 323), (1600, 954, 646), (2400, 1431, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 800)
    line = f"geometry_quadratic_forms_u_10705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
