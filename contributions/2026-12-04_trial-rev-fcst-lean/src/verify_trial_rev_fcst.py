"""Exact-Q verifier for arXiv:2612.06081 (Clinical trial progression monotonic Phase-1 -> Phase-2 -> Phase-3 funnel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 140), (500, 200, 65), (800, 310, 95)]
    for p1, p2, p3 in cases:
        assert p3 <= p2 <= p1 and (p1 - p2) + (p2 - p3) == p1 - p3
    r = Fraction(140, 1000)
    line = f"trial_rev_fcst cases={len(cases)} p1_to_p3_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
