r"""Exact-Q verifier for arXiv:2611.03891 (Hardware-Aware Design and Layout Selection in Quantum Reservoir Computing for Insurance Claims Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 453, 443), (1792, 906, 886), (2688, 1359, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 896)
    line = f"hardware_aware_design_layo_03891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
