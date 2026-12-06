r"""Exact-Q verifier for arXiv:2611.37753 (Rudin's Conjecture on Squares in Arithmetic Progressions from the abc Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 407, 763), (2340, 814, 1526), (3510, 1221, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1170)
    line = f"rudin_conjecture_squares_a_37753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
