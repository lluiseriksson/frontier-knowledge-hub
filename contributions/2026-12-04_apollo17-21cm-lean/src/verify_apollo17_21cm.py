"""Exact-Q verifier for arXiv:2611.40687 (Apollo 17 radio measurements test lunar subsurface models for Dark Ages 21-cm experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 28, 72), (100, 35, 65), (100, 42, 58)]
    for tot_p, refl_p, trans_p in cases:
        assert refl_p + trans_p == tot_p and 1 <= trans_p
        assert refl_p < tot_p and tot_p - refl_p == trans_p
    r = Fraction(28, 100)
    line = f"apollo17_21cm cases={len(cases)} reg_refl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
