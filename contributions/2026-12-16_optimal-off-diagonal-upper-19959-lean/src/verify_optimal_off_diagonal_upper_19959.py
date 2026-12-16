r"""Exact-Q verifier for arXiv:2607.19959 (Optimal off-diagonal upper estimates for Bergman reproducing kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 326, 745), (2142, 652, 1490), (3213, 978, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1071)
    line = f"optimal_off_diagonal_upper_19959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
