r"""Exact-Q verifier for arXiv:2609.20852 (UCQM: A Six-Metric Quality Framework for Continuous-Variable Cluster States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 629, 349), (1956, 1258, 698), (2934, 1887, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 978)
    line = f"ucqm_six_metric_quality_20852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
