"""Exact-Q verifier for arXiv:2612.01571 (RADA online e-commerce traffic allocation quota cost)."""
import hashlib
from fractions import Fraction

def main():
    b_tot, q_min = 1000, 150
    v_mat, v_new = Fraction(12, 10), Fraction(8, 10)
    gmv_uncon = b_tot * v_mat
    gmv_quota = (b_tot - q_min) * v_mat + q_min * v_new
    opp_cost = gmv_uncon - gmv_quota
    assert opp_cost == q_min * (v_mat - v_new) == Fraction(60, 1)
    line = f"uncon={gmv_uncon} quota={gmv_quota} opp_cost={opp_cost}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
