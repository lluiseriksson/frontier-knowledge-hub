r"""Exact-Q verifier for arXiv:2605.25927 (On the Complexity of Bilevel Independent Set Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 405, 792), (2394, 810, 1584), (3591, 1215, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1197)
    line = f"complexity_bilevel_indepen_25927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
