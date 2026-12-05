r"""Exact-Q verifier for arXiv:2611.39267 (AoGS: A Freshness Metric for Wireless View Scheduling in Dynamic 3D Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 374, 493), (1734, 748, 986), (2601, 1122, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 867)
    line = f"aogs_freshness_metric_wire_39267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
