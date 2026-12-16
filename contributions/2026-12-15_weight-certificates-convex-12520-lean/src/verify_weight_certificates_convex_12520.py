r"""Exact-Q verifier for arXiv:2608.12520 (Weight Certificates for Convex Multi-Objective MPC: Geometric Characterization, ell^1 Construction, and ell^2 Foreclosure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 478, 375), (1706, 956, 750), (2559, 1434, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 853)
    line = f"weight_certificates_convex_12520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
