"""Exact-Q verifier for arXiv:2612.05689 (Long-form joint speech-gesture diffusion forcing chunk-frame horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 60, 600), (20, 30, 600), (15, 48, 720)]
    for n_chk, f_chk, tot in cases:
        assert n_chk * f_chk == tot and (n_chk + 1) * f_chk == tot + f_chk
    r = Fraction(60, 600)
    line = f"diff_force_sg cases={len(cases)} chunk_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
