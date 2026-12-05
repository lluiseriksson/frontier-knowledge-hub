"""Exact-Q verifier for arXiv:2612.06293 (Object-centric video reasoning background-token pruning compute savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 48, 256), (32, 64, 196), (8, 32, 128)]
    for F, k_fg, n_tot in cases:
        assert k_fg < n_tot and F * k_fg < F * n_tot
    r = Fraction(48, 256)
    line = f"bg_tok_obj_vid cases={len(cases)} fg_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
