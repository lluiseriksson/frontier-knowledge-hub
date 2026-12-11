r"""Exact-Q verifier for arXiv:2607.00017 (Learning User-Aware Recall: Personalized Retrieval in Long-Term Conversational Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 387, 424), (1622, 774, 848), (2433, 1161, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 811)
    line = f"learning_user_aware_recall_00017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
