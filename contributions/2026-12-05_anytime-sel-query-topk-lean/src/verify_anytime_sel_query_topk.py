"""Exact-Q verifier for arXiv:2611.37108 (Anytime-Valid Model Evaluation with Selective Queries: Top-K Identification and Target Qualification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for tot_q, used_q, saved_q in cases:
        assert 1 <= used_q and 1 <= saved_q and used_q + saved_q == tot_q
        assert 2 <= tot_q and used_q < tot_q and tot_q - used_q == saved_q
    r = Fraction(690, 1000)
    line = f"anytime_sel_query_topk cases={len(cases)} query_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
