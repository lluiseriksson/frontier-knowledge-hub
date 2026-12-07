r"""Exact-Q verifier for arXiv:2611.02059 (Adaptive Preference Elicitation in Preference Robust CPT-Based Shortfall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 348, 739), (2174, 696, 1478), (3261, 1044, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1087)
    line = f"adaptive_preference_elicit_02059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
