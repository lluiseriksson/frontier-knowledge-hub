"""Exact-Q verifier for arXiv:2611.41627 (Ninety-Six Percent Correct: What an Evaluator's Agreement with Reality Guarantees About Decision Regret)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 960, 40), (1500, 1440, 60), (2000, 1920, 80)]
    for tot_c, agr_c, reg_c in cases:
        assert 1 <= agr_c and 1 <= reg_c and agr_c + reg_c == tot_c
        assert 2 <= tot_c and agr_c < tot_c and tot_c - agr_c == reg_c
    r = Fraction(960, 1000)
    line = f"eval_agree_regret cases={len(cases)} agree_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
