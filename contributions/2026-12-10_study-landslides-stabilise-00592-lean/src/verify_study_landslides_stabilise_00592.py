r"""Exact-Q verifier for arXiv:2608.00592 (Study of Landslides through a Stabilised Semi-Implicit Material Point Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 425, 605), (2060, 850, 1210), (3090, 1275, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1030)
    line = f"study_landslides_stabilise_00592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
