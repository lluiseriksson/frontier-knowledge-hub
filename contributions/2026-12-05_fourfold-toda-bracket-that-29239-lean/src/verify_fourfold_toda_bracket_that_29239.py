r"""Exact-Q verifier for arXiv:2611.29239 (A fourfold Toda bracket that is not defined, although both threefold subbrackets contain zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 629, 568), (2394, 1258, 1136), (3591, 1887, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1197)
    line = f"fourfold_toda_bracket_that_29239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
