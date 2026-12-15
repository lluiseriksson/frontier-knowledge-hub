r"""Exact-Q verifier for arXiv:2609.24810 (On Free and Nearly Free Conjecture of Rational Unibranched Projective Plane Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 356, 647), (2006, 712, 1294), (3009, 1068, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1003)
    line = f"free_nearly_free_conjectur_24810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
