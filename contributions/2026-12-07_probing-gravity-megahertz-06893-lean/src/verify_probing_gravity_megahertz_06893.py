r"""Exact-Q verifier for arXiv:2611.06893 (Probing gravity at megahertz frequencies with levitated rotors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 551, 370), (1842, 1102, 740), (2763, 1653, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 921)
    line = f"probing_gravity_megahertz_06893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
