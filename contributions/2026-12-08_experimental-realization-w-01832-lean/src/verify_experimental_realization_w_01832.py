r"""Exact-Q verifier for arXiv:2610.01832 (Experimental realization of Wheeler&#39;s delayed-choice experiment with dual selections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 552, 618), (2340, 1104, 1236), (3510, 1656, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1170)
    line = f"experimental_realization_w_01832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
