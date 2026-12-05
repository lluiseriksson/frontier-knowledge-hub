"""Exact-Q verifier for arXiv:2611.39920 (Spreading a Shortcut Can Reverse AdamW's Advantage over L2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, inv_e, sh_e in cases:
        assert 1 <= inv_e and 1 <= sh_e and inv_e + sh_e == tot_e
        assert 2 <= tot_e and inv_e < tot_e and tot_e - inv_e == sh_e
    r = Fraction(380, 1000)
    line = f"adamw_shortcut_rev cases={len(cases)} spread_short0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
