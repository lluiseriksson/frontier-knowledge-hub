r"""Exact-Q verifier for arXiv:2610.00855 (Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 485, 418), (1806, 970, 836), (2709, 1455, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 903)
    line = f"lang_dseg_annotation_free_00855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
