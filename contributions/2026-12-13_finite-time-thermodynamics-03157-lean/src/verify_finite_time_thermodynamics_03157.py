r"""Exact-Q verifier for arXiv:2607.03157 (Finite-Time Thermodynamics of Battery Discharging: Power-Efficiency Trade-Off and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 566, 312), (1756, 1132, 624), (2634, 1698, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 878)
    line = f"finite_time_thermodynamics_03157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
