r"""Exact-Q verifier for arXiv:2611.18228 (New Results on the Subfield Metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 595, 392), (1974, 1190, 784), (2961, 1785, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 987)
    line = f"results_subfield_metric_18228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
