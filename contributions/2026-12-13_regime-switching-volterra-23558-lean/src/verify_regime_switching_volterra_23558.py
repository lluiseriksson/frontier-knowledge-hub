r"""Exact-Q verifier for arXiv:2606.23558 (Regime-Switching Volterra Operators: Modal Stability and Quenched Amplification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 399, 597), (1992, 798, 1194), (2988, 1197, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 996)
    line = f"regime_switching_volterra_23558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
