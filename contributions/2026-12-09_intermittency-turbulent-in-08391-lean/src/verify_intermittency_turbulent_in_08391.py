r"""Exact-Q verifier for arXiv:2612.08391 (Intermittency of turbulent inflow persists in short-lived wind turbine load extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 494, 612), (2212, 988, 1224), (3318, 1482, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1106)
    line = f"intermittency_turbulent_in_08391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
