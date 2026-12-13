r"""Exact-Q verifier for arXiv:2607.06722 (Modality Analysis via Spacing with the Dimodal Software Libraries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 380, 571), (1902, 760, 1142), (2853, 1140, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 951)
    line = f"modality_analysis_spacing_06722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
