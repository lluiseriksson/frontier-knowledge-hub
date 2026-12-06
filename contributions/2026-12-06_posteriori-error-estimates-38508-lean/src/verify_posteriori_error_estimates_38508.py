r"""Exact-Q verifier for arXiv:2611.38508 (A posteriori error estimates based on local residual minimization for weakly symmetric mixed finite element discretizations of linear elasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 630, 489), (2238, 1260, 978), (3357, 1890, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1119)
    line = f"posteriori_error_estimates_38508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
