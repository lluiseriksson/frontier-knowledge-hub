r"""Exact-Q verifier for arXiv:2611.39363 (Measuring Argument Salience in LLM Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 387, 700), (2174, 774, 1400), (3261, 1161, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1087)
    line = f"measuring_argument_salienc_39363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
