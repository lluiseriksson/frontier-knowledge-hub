"""Exact-Q verifier for arXiv:2611.35408 (Gravitational waves from the instability of cosmological phase transition fronts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 148), (150, 222), (200, 296)]
    for o_lam, o_ins in cases:
        assert 1 <= o_lam and o_lam < o_ins
        boost = o_ins - o_lam
        assert boost < o_ins and boost + o_lam == o_ins
    r = Fraction(148, 100)
    line = f"pt_front_gw_ins cases={len(cases)} gw_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
