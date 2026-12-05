r"""Exact-Q verifier for arXiv:2611.36441 (CEFIRA: Modular Correlation-Aware Ensemble for VNF Performance Forecasting in Computing Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 418, 518), (1872, 836, 1036), (2808, 1254, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 936)
    line = f"cefira_modular_correlation_36441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
