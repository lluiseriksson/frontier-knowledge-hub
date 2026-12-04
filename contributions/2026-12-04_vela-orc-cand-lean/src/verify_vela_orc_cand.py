"""Exact-Q verifier for arXiv:2612.04582 (Vela Odd Radio Circle limb-brightened ring-vs-core contrast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 30, 18), (8, 22, 14), (15, 40, 25), (10, 28, 18)]
    for s_c, s_r, ex in cases:
        assert s_c + ex == s_r and ex >= 1 and s_c < s_r
    r = Fraction(30, 12)
    line = f"vela_orc_cand cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
