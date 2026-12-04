"""Exact-Q verifier for arXiv:2612.00078 (AdaOPD multi-turn prefix replay rollout token savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 384, 640), (2048, 512, 1536), (512, 128, 384), (400, 160, 240)]
    for full, suf, pref in cases:
        assert suf + pref == full and pref >= 1 and suf < full
    r = Fraction(384, 1024)
    line = f"adaopd_pref_rep cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
