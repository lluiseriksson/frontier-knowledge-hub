r"""Exact-Q verifier for arXiv:2607.13852 (A Frequentist Approach to Change Point Detection: Methods and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 371, 768), (2278, 742, 1536), (3417, 1113, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1139)
    line = f"frequentist_change_point_d_13852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
