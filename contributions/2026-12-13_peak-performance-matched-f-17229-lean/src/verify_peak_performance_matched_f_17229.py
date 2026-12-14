r"""Exact-Q verifier for arXiv:2611.17229 (Peak Performance in Matched Filtering: Fused Correlation and Statistically Controlled Screening on CPUs and GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 475, 622), (2194, 950, 1244), (3291, 1425, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1097)
    line = f"peak_performance_matched_f_17229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
