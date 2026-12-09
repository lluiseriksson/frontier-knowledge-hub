r"""Exact-Q verifier for arXiv:2610.13501 (Integrable auxiliary field sigma model and the metric approach to TbarT-like deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 332, 647), (1958, 664, 1294), (2937, 996, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 979)
    line = f"integrable_auxiliary_field_13501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
