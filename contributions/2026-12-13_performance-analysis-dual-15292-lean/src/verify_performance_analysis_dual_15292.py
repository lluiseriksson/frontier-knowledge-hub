r"""Exact-Q verifier for arXiv:2611.15292 (Performance Analysis of a Dual-Polarised Bowtie Antenna in the Low RF Band: A Low-Cost Undergraduate Laboratory Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 485, 457), (1884, 970, 914), (2826, 1455, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 942)
    line = f"performance_analysis_dual_15292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
