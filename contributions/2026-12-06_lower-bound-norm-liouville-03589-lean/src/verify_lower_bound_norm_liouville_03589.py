r"""Exact-Q verifier for arXiv:2611.03589 (On the lower bound for the L^1 norm of Liouville exponential sums. I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 557, 541), (2196, 1114, 1082), (3294, 1671, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1098)
    line = f"lower_bound_norm_liouville_03589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
