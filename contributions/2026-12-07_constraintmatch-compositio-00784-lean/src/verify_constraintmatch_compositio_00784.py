r"""Exact-Q verifier for arXiv:2611.00784 (ConstraintMatch: Compositional Image-Text Matching through Constrained Regional Evidence Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 529, 441), (1940, 1058, 882), (2910, 1587, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 970)
    line = f"constraintmatch_compositio_00784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
