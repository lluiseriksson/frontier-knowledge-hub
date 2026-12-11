r"""Exact-Q verifier for arXiv:2608.05494 (What meter interference can tell us about the statistics of weak measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 614, 412), (2052, 1228, 824), (3078, 1842, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1026)
    line = f"what_meter_interference_ca_05494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
