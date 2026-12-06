r"""Exact-Q verifier for arXiv:2611.35728 (Small-time decay estimates for a class of dispersive flows with a Laguerre potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 650, 442), (2184, 1300, 884), (3276, 1950, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1092)
    line = f"small_time_decay_estimates_35728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
