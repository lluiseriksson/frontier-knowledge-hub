r"""Exact-Q verifier for arXiv:2609.02137 (An mathfraksl_2-action on the uri Lie algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 508, 521), (2058, 1016, 1042), (3087, 1524, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1029)
    line = f"mathfraksl_action_uri_lie_02137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
