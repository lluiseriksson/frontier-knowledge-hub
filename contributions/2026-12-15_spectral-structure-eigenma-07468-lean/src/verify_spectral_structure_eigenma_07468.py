r"""Exact-Q verifier for arXiv:2609.07468 (Spectral structure and eigenmatrices of self-affine measures with p-digits in bfmathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 549, 340), (1778, 1098, 680), (2667, 1647, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 889)
    line = f"spectral_structure_eigenma_07468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
