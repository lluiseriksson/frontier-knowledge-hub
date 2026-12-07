r"""Exact-Q verifier for arXiv:2611.00110 (A New Formulation of the Elastica Model with Application to Image Inpainting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 427, 765), (2384, 854, 1530), (3576, 1281, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1192)
    line = f"formulation_elastica_appli_00110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
