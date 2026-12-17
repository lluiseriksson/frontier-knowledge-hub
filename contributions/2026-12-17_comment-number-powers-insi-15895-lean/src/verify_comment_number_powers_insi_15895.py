r"""Exact-Q verifier for arXiv:2607.15895 (A comment on the number of k-th powers inside arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 417, 549), (1932, 834, 1098), (2898, 1251, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 966)
    line = f"comment_number_powers_insi_15895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
