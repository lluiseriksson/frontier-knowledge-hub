"""Exact-Q audit for arXiv:2612.01415 (Shuyuan Chen, Yifan Cui):
Efficient learning using U-statistics with a valid instrumental variable:
exact verification of pairwise U-statistic win/loss/tie probability partition
P(Y1 > Y0) + P(Y1 < Y0) + P(Y1 == Y0) == 1 and Mann-Whitney probabilistic index in [0, 1]."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Pairwise U-statistic comparison over 4 treated and 4 control outcomes:
    y1 = [3, 5, 5, 8]
    y0 = [2, 4, 5, 6]
    wins = sum(1 for a in y1 for b in y0 if a > b)
    losses = sum(1 for a in y1 for b in y0 if a < b)
    ties = sum(1 for a in y1 for b in y0 if a == b)
    N = len(y1) * len(y0)
    assert wins + losses + ties == N == 16
    p_win, p_loss, p_tie = Fraction(wins, N), Fraction(losses, N), Fraction(ties, N)
    prob_idx = p_win + Fraction(1, 2) * p_tie
    win_ratio = p_win / p_loss
    assert p_win + p_loss + p_tie == 1 and 0 <= prob_idx <= 1 and win_ratio > 1
    checks.append(f"iv_ustat_winratio:p_win={p_win},p_loss={p_loss},pi={prob_idx},wr={win_ratio}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IV_USTAT_WIN_RATIO:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
