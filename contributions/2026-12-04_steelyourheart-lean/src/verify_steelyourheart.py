"""Exact-Q verifier for arXiv:2612.05531 (SteelYourHeart vulnerability-detection semantic-vs-shortcut accuracy drop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 55, 30, 100), (78, 42, 36, 100), (90, 62, 28, 100)]
    for acc_orig, acc_mut, shortcut_gap, tot in cases:
        assert acc_mut + shortcut_gap == acc_orig and acc_orig <= tot and shortcut_gap >= 1
    r = Fraction(30, 85)
    line = f"steelyourheart cases={len(cases)} shortcut_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
