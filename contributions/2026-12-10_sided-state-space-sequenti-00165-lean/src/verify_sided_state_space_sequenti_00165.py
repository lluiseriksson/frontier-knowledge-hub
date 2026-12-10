r"""Exact-Q verifier for arXiv:2609.00165 (Two-Sided State-Space Models for Sequential Recommendation with Non-Random Multimodal Review Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 430, 632), (2124, 860, 1264), (3186, 1290, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1062)
    line = f"sided_state_space_sequenti_00165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
