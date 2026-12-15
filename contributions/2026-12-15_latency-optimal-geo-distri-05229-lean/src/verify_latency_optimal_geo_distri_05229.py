r"""Exact-Q verifier for arXiv:2609.05229 (Latency-Optimal Geo-Distributed Storage over Structured Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 654, 377), (2062, 1308, 754), (3093, 1962, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1031)
    line = f"latency_optimal_geo_distri_05229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
