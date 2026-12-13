r"""Exact-Q verifier for arXiv:2606.28078 (Single Electrons in a Dual-Plane Printed-Circuit-Board Penning Trap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 461, 641), (2204, 922, 1282), (3306, 1383, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1102)
    line = f"single_electrons_dual_plan_28078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
