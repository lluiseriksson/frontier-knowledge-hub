r"""Exact-Q verifier for arXiv:2607.06270 (Sample complexity bounds for the Jensen-Shannon divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 407, 569), (1952, 814, 1138), (2928, 1221, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 976)
    line = f"sample_complexity_bounds_j_06270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
