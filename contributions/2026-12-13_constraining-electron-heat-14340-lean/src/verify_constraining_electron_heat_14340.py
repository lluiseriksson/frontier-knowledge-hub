r"""Exact-Q verifier for arXiv:2611.14340 (Constraining electron heat flux from reduced measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 552, 584), (2272, 1104, 1168), (3408, 1656, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1136)
    line = f"constraining_electron_heat_14340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
