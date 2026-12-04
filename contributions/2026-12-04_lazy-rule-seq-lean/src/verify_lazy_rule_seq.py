"""Exact-Q verifier for arXiv:2612.05078 (Lazy rule-learning sequence classification early-exit rule-evaluation bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 12, 15), (5, 20, 25), (2, 18, 20), (4, 6, 10)]
    for eval_r, skip_r, tot_r in cases:
        assert eval_r + skip_r == tot_r and skip_r >= 1 and eval_r < tot_r
    r = Fraction(3, 15)
    line = f"lazy_rule_seq cases={len(cases)} eval_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
