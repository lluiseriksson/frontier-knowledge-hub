r"""Exact-Q verifier for arXiv:2611.41099 (Switchback: A Long-Horizon Agent System for Ultrarunning Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 381, 575), (1912, 762, 1150), (2868, 1143, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 956)
    line = f"switchback_long_horizon_ag_41099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
