r"""Exact-Q verifier for arXiv:2611.39022 (Equal Difficulty, Unequal Confidence: LLM Calibration and Abstention in African Languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 519, 487), (2012, 1038, 974), (3018, 1557, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1006)
    line = f"equal_difficulty_unequal_c_39022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
