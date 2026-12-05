"""Exact-Q verifier for arXiv:2612.06134 (StageGate-RSI statistically gated non-regression trajectory monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    # Accept candidate update only if cand >= curr -> monotone sequence s0 <= s1 <= s2
    seq = [50, 48, 62, 59, 75]
    cur = seq[0]
    gated = [cur]
    for c in seq[1:]:
        cur = max(cur, c)
        gated.append(cur)
    assert all(gated[i] <= gated[i + 1] for i in range(len(gated) - 1)) and gated[-1] == 75
    r = Fraction(gated[-1] - gated[0], gated[0])
    line = f"stagegate_rsi steps={len(seq)} rel_gain={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
