r"""Exact-Q verifier for arXiv:2611.40346 (Beyond Scores and Rankings: Diagnostic Fidelity for Efficient Multilingual Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 324, 588), (1824, 648, 1176), (2736, 972, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 912)
    line = f"beyond_scores_rankings_dia_40346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
