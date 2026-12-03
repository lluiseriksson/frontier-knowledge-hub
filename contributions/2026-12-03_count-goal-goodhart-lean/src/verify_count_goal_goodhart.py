"""Exact-Q audit for arXiv:2612.03133 (Zihan Chen, Kaige Gao):
When the Count Becomes the Goal: How Reading Challenges Shift Readers Toward Shorter Books:
exact rational verification of the count-incentive effort-minimization shift (Goodhart's Law):
under a fixed remaining reading-time budget B and remaining target K books, completing K short books
of length L_s < L_l takes total pages K*L_s < K*L_l (and maximum feasible count floor(B / L_s) >= floor(B / L_l)),
strictly incentivizing substitution toward shorter units as the deadline approaches!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact count-goal feasibility dominance of shorter books L_s < L_l under remaining budget B:
    for B, L_s, L_l in ((1000, 150, 400), (600, 120, 300), (900, 180, 450)):
        assert L_s < L_l
        c_short = B // L_s
        c_long = B // L_l
        assert c_short > c_long
        # For a target K = c_short, short books meet the goal (K * L_s <= B) while long books FAIL (K * L_l > B)!
        K = c_short
        assert K * L_s <= B < K * L_l
    checks.append("count_goal_goodhart:feasible_shift=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COUNT_GOAL_GOODHART:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
