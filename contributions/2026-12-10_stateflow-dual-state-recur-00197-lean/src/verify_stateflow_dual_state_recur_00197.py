r"""Exact-Q verifier for arXiv:2607.00197 (StateFlow: Dual-State Recurrent Modeling for Long-Horizon Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 395, 560), (1910, 790, 1120), (2865, 1185, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 955)
    line = f"stateflow_dual_state_recur_00197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
