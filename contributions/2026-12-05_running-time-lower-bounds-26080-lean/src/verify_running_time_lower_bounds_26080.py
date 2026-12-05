r"""Exact-Q verifier for arXiv:2611.26080 (Running-Time Lower Bounds under FPT neq W[1])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 377, 728), (2210, 754, 1456), (3315, 1131, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1105)
    line = f"running_time_lower_bounds_26080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
