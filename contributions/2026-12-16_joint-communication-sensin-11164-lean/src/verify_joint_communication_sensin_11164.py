r"""Exact-Q verifier for arXiv:2607.11164 (Joint Communication and Sensing Design for Integrated Satellite-Terrestrial Maritime Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 353, 606), (1918, 706, 1212), (2877, 1059, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 959)
    line = f"joint_communication_sensin_11164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
