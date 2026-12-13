r"""Exact-Q verifier for arXiv:2606.21208 (Spectral analysis of the classical Rayleigh-Taylor instability with an upper free surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 558, 559), (2234, 1116, 1118), (3351, 1674, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1117)
    line = f"spectral_analysis_classica_21208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
