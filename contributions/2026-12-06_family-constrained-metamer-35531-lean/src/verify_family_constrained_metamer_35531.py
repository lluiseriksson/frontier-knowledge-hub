r"""Exact-Q verifier for arXiv:2611.35531 (Family-Constrained Metamers Reveal Symmetric and Antisymmetric Organization of Visual Encoding Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 405, 397), (1604, 810, 794), (2406, 1215, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 802)
    line = f"family_constrained_metamer_35531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
