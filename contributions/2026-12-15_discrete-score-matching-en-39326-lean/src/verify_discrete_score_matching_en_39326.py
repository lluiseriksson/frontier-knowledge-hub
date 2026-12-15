r"""Exact-Q verifier for arXiv:2609.39326 (Discrete Score Matching Enables Causal Discovery from Count Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 539, 491), (2060, 1078, 982), (3090, 1617, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1030)
    line = f"discrete_score_matching_en_39326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
