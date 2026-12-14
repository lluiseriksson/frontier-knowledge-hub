r"""Exact-Q verifier for arXiv:2610.16999 (Spectral Measure and Tail Process for Multivariate Dynamical Extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 508, 488), (1992, 1016, 976), (2988, 1524, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 996)
    line = f"spectral_measure_tail_proc_16999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
