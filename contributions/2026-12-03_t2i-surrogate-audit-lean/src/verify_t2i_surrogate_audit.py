"""Exact-Q verifier for arXiv:2612.03974 (Bias Before Pixels surrogate auditing speedup)."""
import hashlib
from fractions import Fraction

def main():
    p_prompts, b_imgs, c_diff, c_surr = 1000, 64, 500, 1
    direct = p_prompts * b_imgs * c_diff
    surr = p_prompts * c_surr
    assert surr < direct
    speedup = Fraction(direct, surr)
    assert speedup == Fraction(32000, 1)
    line = f"direct={direct} surr={surr} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
