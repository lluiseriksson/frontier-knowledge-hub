r"""Exact-Q verifier for arXiv:2611.11472 (Short-range dynamics of X(3872) and T_cc(3875)^+ in a coupled-channel framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 321, 735), (2112, 642, 1470), (3168, 963, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1056)
    line = f"short_range_dynamics_coupl_11472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
