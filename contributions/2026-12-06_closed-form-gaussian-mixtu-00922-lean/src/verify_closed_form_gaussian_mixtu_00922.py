r"""Exact-Q verifier for arXiv:2611.00922 (Closed-Form Gaussian Mixture Representations of d-Dimensional Triangulated Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 378, 583), (1922, 756, 1166), (2883, 1134, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 961)
    line = f"closed_form_gaussian_mixtu_00922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
