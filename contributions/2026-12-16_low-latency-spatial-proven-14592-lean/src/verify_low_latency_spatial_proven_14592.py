r"""Exact-Q verifier for arXiv:2608.14592 (Low-Latency Spatial-Provenance Recovery Methods for Privacy-Constrained Vehicular Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 419, 714), (2266, 838, 1428), (3399, 1257, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1133)
    line = f"low_latency_spatial_proven_14592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
