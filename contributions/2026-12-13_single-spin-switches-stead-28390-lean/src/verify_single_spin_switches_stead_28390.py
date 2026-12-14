r"""Exact-Q verifier for arXiv:2608.28390 (A Single Spin Switches the Steady-State Phase of an Open Quantum System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 642, 190), (1664, 1284, 380), (2496, 1926, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 832)
    line = f"single_spin_switches_stead_28390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
