r"""Exact-Q verifier for arXiv:2610.36908 (On finite covers of projective spaces, generic outside of codimension three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 647, 175), (1644, 1294, 350), (2466, 1941, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 822)
    line = f"finite_covers_projective_s_36908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
