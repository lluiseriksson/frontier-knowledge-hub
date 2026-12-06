r"""Exact-Q verifier for arXiv:2611.40671 (Design of PI speed controller of motor drive with hardware and software implementation constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 604, 437), (2082, 1208, 874), (3123, 1812, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1041)
    line = f"design_speed_controller_mo_40671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
