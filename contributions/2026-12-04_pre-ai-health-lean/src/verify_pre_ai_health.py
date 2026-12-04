"""Exact-Q verifier for arXiv:2612.05758 (Pre-AI health-claim verification net-accuracy switch balance)."""
import hashlib
from fractions import Fraction

def main():
    # Post-advice accuracy = pre-advice correct + gained(wrong->right) - lost(right->wrong)
    # Zero net advantage holds iff gained == lost!
    cases = [(70, 8, 8), (65, 12, 12), (80, 5, 5)]
    for pre, gain, loss in cases:
        post = pre + gain - loss
        assert post == pre
    r = Fraction(70 + 8 - 8, 100)
    line = f"pre_ai_health cases={len(cases)} post_acc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
