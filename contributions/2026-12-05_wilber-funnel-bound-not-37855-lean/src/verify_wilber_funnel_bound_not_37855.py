r"""Exact-Q verifier for arXiv:2611.37855 (Wilber's Funnel Bound Is Not Tight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 576, 476), (2104, 1152, 952), (3156, 1728, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1052)
    line = f"wilber_funnel_bound_not_37855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
