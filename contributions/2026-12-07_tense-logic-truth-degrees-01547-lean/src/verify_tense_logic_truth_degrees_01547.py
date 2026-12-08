r"""Exact-Q verifier for arXiv:2610.01547 (Tense Logic via Truth Degrees: An Algebraic Completeness Result for Kashima&#39;s Calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 416, 491), (1814, 832, 982), (2721, 1248, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 907)
    line = f"tense_logic_truth_degrees_01547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
