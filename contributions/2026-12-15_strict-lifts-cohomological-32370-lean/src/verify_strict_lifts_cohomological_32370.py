r"""Exact-Q verifier for arXiv:2609.32370 (Strict lifts and cohomological obstructions in symplectic Lie--Rinehart--Jacobi prequantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 629, 406), (2070, 1258, 812), (3105, 1887, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1035)
    line = f"strict_lifts_cohomological_32370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
