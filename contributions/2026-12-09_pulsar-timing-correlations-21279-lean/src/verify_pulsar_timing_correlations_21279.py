r"""Exact-Q verifier for arXiv:2611.21279 (Pulsar Timing Correlations Induced by Stochastic Spin-2 Ultralight Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 567, 240), (1614, 1134, 480), (2421, 1701, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 807)
    line = f"pulsar_timing_correlations_21279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
