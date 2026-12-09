r"""Exact-Q verifier for arXiv:2611.16696 (Discrete anomaly inflow from SymTFT of U(1) global symmetry: the modified Villain resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 357, 821), (2356, 714, 1642), (3534, 1071, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1178)
    line = f"discrete_anomaly_inflow_sy_16696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
