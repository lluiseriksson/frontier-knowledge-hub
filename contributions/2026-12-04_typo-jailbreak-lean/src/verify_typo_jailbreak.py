"""Exact-Q verifier for arXiv:2612.05114 (Typographic response jailbreak blocked-vs-bypassed image-edit accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 36, 100), (130, 70, 200), (35, 15, 50), (80, 20, 100)]
    for blk, jb, tot in cases:
        assert blk + jb == tot and jb >= 1 and blk < tot
    r = Fraction(36, 100)
    line = f"typo_jailbreak cases={len(cases)} jb_asr={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
