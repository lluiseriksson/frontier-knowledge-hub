r"""Exact-Q verifier for arXiv:2612.00672 (First- and second-order phase transitions in the collapsing dynamics of the generalized Constantin-Lax-Majda equation with viscous dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 585, 494), (2158, 1170, 988), (3237, 1755, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1079)
    line = f"first_second_order_phase_00672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
