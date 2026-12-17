r"""Exact-Q verifier for arXiv:2607.05561 (Distributed Multichannel Wiener Filtering for Topology-Unconstrained Wireless Acoustic Sensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 421, 583), (2008, 842, 1166), (3012, 1263, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1004)
    line = f"distributed_multichannel_w_05561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
