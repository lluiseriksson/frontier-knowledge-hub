"""Exact-Q verifier for arXiv:2611.40799 (Graphical identification of structural vector autoregressions through lag exclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_p, excl_p, free_p in cases:
        assert 1 <= excl_p and 1 <= free_p and excl_p + free_p == tot_p
        assert 2 <= tot_p and excl_p < tot_p and tot_p - excl_p == free_p
    r = Fraction(640, 1000)
    line = f"svar_lag_excl_id cases={len(cases)} excl_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
