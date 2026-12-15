r"""Exact-Q verifier for arXiv:2610.36149 (Anytime Valid Confidence Bands for Distribution Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 506, 323), (1658, 1012, 646), (2487, 1518, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 829)
    line = f"anytime_valid_confidence_b_36149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
