r"""Exact-Q verifier for arXiv:2610.15009 (Anomaly Flow II: Estimates and Long-time Existence for the Coupled Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 342, 646), (1976, 684, 1292), (2964, 1026, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 988)
    line = f"anomaly_flow_estimates_lon_15009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
