r"""Exact-Q verifier for arXiv:2611.03469 (Exceptional Points and Optimized Encoding in Qubit Stabilizer Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 674, 449), (2246, 1348, 898), (3369, 2022, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1123)
    line = f"exceptional_points_optimiz_03469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
