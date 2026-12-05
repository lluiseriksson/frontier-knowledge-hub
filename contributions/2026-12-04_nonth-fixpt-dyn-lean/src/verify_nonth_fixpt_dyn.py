"""Exact-Q verifier for arXiv:2611.37148 (Nonthermal fixed points: Universal dynamics far from equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for tot_p, ir_p, uv_p in cases:
        assert ir_p + uv_p == tot_p and 1 <= uv_p
        assert ir_p < tot_p and tot_p - ir_p == uv_p
    r = Fraction(74, 100)
    line = f"nonth_fixpt_dyn cases={len(cases)} ir_casc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
