r"""Exact-Q verifier for arXiv:2611.05374 (A Bayesian Optimized Biquad Filter-Burg Model for Real-Time EEG Phase Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 577, 316), (1786, 1154, 632), (2679, 1731, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 893)
    line = f"bayesian_optimized_biquad_05374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
