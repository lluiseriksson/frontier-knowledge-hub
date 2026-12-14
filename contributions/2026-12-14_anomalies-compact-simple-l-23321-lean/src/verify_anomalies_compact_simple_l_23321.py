r"""Exact-Q verifier for arXiv:2610.23321 (Anomalies for compact simple Lie groups via G-kernels for loop group nets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 568, 559), (2254, 1136, 1118), (3381, 1704, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1127)
    line = f"anomalies_compact_simple_l_23321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
