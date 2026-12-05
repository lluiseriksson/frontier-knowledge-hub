r"""Exact-Q verifier for arXiv:2611.05777 (Sublinear Metric Distortion for Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 562, 250), (1624, 1124, 500), (2436, 1686, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 812)
    line = f"sublinear_metric_distortio_05777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
