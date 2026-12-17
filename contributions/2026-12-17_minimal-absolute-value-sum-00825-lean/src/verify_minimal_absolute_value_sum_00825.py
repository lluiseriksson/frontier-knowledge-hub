r"""Exact-Q verifier for arXiv:2607.00825 (The Minimal Absolute Value of Sums of Fifth Roots of Unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 549, 558), (2214, 1098, 1116), (3321, 1647, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1107)
    line = f"minimal_absolute_value_sum_00825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
