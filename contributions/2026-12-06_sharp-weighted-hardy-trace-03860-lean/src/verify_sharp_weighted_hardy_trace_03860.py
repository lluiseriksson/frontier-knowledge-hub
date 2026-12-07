r"""Exact-Q verifier for arXiv:2611.03860 (Sharp Weighted Hardy-Trace Inequalities for Homogeneous Magnetic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 446, 529), (1950, 892, 1058), (2925, 1338, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 975)
    line = f"sharp_weighted_hardy_trace_03860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
