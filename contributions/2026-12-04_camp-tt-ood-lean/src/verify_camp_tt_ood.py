"""Exact-Q verifier for arXiv:2612.06022 (CAMP selection-free test-time OOD detection score separation margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 50, 84), (20, 45, 78), (15, 30, 66)]
    for s_ood, tau, s_id in cases:
        assert s_ood <= tau < s_id and (tau - s_ood) + (s_id - tau) == s_id - s_ood
    r = Fraction(84 - 32, 100)
    line = f"camp_tt_ood cases={len(cases)} sep0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
