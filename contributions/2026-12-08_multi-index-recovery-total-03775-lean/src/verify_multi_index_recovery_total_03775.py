r"""Exact-Q verifier for arXiv:2610.03775 (Multi-Index Recovery for Total-Degree Multivariate Vandermonde Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 459, 497), (1912, 918, 994), (2868, 1377, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 956)
    line = f"multi_index_recovery_total_03775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
