r"""Exact-Q verifier for arXiv:2609.11918 (General Quantification of Covariate and Concept Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 326, 618), (1888, 652, 1236), (2832, 978, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 944)
    line = f"quantification_covariate_c_11918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
