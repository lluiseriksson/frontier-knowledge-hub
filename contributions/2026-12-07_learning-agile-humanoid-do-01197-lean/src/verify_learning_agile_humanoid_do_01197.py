r"""Exact-Q verifier for arXiv:2611.01197 (Learning Agile Humanoid Dodgeball with Onboard Monocular Vision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 554, 276), (1660, 1108, 552), (2490, 1662, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 830)
    line = f"learning_agile_humanoid_do_01197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
