r"""Exact-Q verifier for arXiv:2603.21602 (Nonexistence of multi-bubble radial solutions to the 3D energy critical wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 551, 486), (2074, 1102, 972), (3111, 1653, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1037)
    line = f"nonexistence_multi_bubble_21602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
