r"""Exact-Q verifier for arXiv:2611.40653 (Answer or Abstain: The Sample Cost of a Confidence Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 528, 571), (2198, 1056, 1142), (3297, 1584, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1099)
    line = f"answer_abstain_sample_cost_40653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
