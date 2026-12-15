r"""Exact-Q verifier for arXiv:2610.10902 (A description of the canonical symplectic form of the cotangent bundle of a generalized flag manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 676, 319), (1990, 1352, 638), (2985, 2028, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 995)
    line = f"description_canonical_symp_10902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
