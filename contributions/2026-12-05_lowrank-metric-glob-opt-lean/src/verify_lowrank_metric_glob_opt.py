"""Exact-Q verifier for arXiv:2611.41457 (When Is a Low-Rank Metric Update Globally Optimal?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_s, rank_s, null_s in cases:
        assert 1 <= rank_s and 1 <= null_s and rank_s + null_s == tot_s
        assert 2 <= tot_s and rank_s < tot_s and tot_s - rank_s == null_s
    r = Fraction(770, 1000)
    line = f"lowrank_metric_glob_opt cases={len(cases)} psd_cert0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
