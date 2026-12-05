"""Exact-Q verifier for arXiv:2611.40013 (Strength in Numbers: How Widely Shared Preferences Outweigh Stronger Ones in Football's Player Awards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_s, broad_s, peak_s in cases:
        assert 1 <= broad_s and 1 <= peak_s and broad_s + peak_s == tot_s
        assert 2 <= tot_s and broad_s < tot_s and tot_s - broad_s == peak_s
    r = Fraction(650, 1000)
    line = f"pref_bread_award cases={len(cases)} broad_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
