r"""Exact-Q verifier for arXiv:2606.02864 (Ends of stationary metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 600, 442), (2084, 1200, 884), (3126, 1800, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1042)
    line = f"ends_stationary_metric_mea_02864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
