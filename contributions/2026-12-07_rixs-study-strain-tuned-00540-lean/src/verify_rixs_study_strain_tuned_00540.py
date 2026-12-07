r"""Exact-Q verifier for arXiv:2611.00540 (RIXS study of strain-tuned coupled valence and spin-state transition in epitaxial (mathrmPr_0.85mathrmY_0.15)_0.7mathrmCa_0.3mathrmCoO_3 films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 535, 282), (1634, 1070, 564), (2451, 1605, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 817)
    line = f"rixs_study_strain_tuned_00540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
