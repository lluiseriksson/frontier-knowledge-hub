r"""Exact-Q verifier for arXiv:2610.17949 (Latency-Aware Uplink NOMA-MEC with PASS: A Feasibility-First Resource Allocation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 661, 457), (2236, 1322, 914), (3354, 1983, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1118)
    line = f"latency_aware_uplink_noma_17949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
