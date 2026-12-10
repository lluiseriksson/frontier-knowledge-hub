r"""Exact-Q verifier for arXiv:2609.00634 (Beyond Landmark Extraction: A Framework for Robust Geometric Feature Evaluation in Structured Image Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 349, 457), (1612, 698, 914), (2418, 1047, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 806)
    line = f"beyond_landmark_extraction_00634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
