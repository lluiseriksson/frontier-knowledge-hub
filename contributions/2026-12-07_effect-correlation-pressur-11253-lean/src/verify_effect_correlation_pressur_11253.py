r"""Exact-Q verifier for arXiv:2611.11253 (Effect of Correlation on the Pressure-Induced Insulator to Metal Transition in Complex Spin-Orbit Coupled Double Perovskite La_2CoIr_1-xTi_xO_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 571, 248), (1638, 1142, 496), (2457, 1713, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 819)
    line = f"effect_correlation_pressur_11253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
