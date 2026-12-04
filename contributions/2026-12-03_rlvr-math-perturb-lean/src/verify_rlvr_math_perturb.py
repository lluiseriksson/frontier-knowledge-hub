"""Exact-Q verifier for arXiv:2612.03956 (RLVR old-answer contamination on MATH-Perturb)."""
import hashlib
from fractions import Fraction

def main():
    # Base model: 20 total errors (6 old-answer, 14 novel) -> old share = 30%
    # RLVR model: 12 total errors (7 old-answer, 5 novel) -> fewer total errors, higher old-answer share (58.3%)!
    e_old_0, e_new_0 = 6, 14
    e_old_1, e_new_1 = 7, 5
    tot0, tot1 = e_old_0 + e_new_0, e_old_1 + e_new_1
    assert tot1 < tot0
    assert Fraction(e_old_1, tot1) > Fraction(e_old_0, tot0)
    line = f"tot:{tot0}->{tot1} old_share:{Fraction(e_old_0,tot0)}->{Fraction(e_old_1,tot1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
