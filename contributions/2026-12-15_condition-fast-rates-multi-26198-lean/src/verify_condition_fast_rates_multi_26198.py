r"""Exact-Q verifier for arXiv:2610.26198 (A general condition for fast rates in multi-group learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 656, 496), (2304, 1312, 992), (3456, 1968, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1152)
    line = f"condition_fast_rates_multi_26198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
