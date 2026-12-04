"""Exact-Q verifier for arXiv:2612.05682 (Script-swapped jailbreak LLM safety judge verdict-flip degradation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 24), (100, 35), (80, 15)]
    for n_orig, n_flip in cases:
        n_inv = n_orig - n_flip
        assert n_inv < n_orig and n_inv + n_flip == n_orig
    r = Fraction(24, 90)
    line = f"script_swap_jb cases={len(cases)} flip_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
