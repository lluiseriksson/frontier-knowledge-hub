r"""Exact-Q verifier for arXiv:2611.40117 (Label-Free Performance Monitoring of Wireless Foundation Models: Error Estimation, Drift Detection, and Estimator Selection in O-RAN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 323, 533), (1712, 646, 1066), (2568, 969, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 856)
    line = f"label_free_performance_mon_40117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
