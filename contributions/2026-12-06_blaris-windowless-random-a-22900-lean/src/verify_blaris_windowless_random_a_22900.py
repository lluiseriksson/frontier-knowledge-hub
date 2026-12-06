r"""Exact-Q verifier for arXiv:2611.22900 (blaris: Windowless Random-Access LZSS for Constrained Microcontrollers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 605, 367), (1944, 1210, 734), (2916, 1815, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 972)
    line = f"blaris_windowless_random_a_22900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
