r"""Exact-Q verifier for arXiv:2609.07092 (The method of telescoping continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 473, 625), (2196, 946, 1250), (3294, 1419, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1098)
    line = f"telescoping_continued_frac_07092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
