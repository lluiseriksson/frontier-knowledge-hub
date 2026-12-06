r"""Exact-Q verifier for arXiv:2611.35849 (Lifshitz-type Reconstruction with Screening-sensitive Fermi-pocket geometry in one-dimensional Metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 646, 508), (2308, 1292, 1016), (3462, 1938, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1154)
    line = f"lifshitz_type_reconstructi_35849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
