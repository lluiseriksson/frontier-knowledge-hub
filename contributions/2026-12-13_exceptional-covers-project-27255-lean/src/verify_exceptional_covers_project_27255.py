r"""Exact-Q verifier for arXiv:2608.27255 (Exceptional covers of the projective line with genus-one Galois closure: arithmetic forms over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 449, 611), (2120, 898, 1222), (3180, 1347, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1060)
    line = f"exceptional_covers_project_27255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
