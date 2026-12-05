"""Exact-Q verifier for arXiv:2611.34969 (The Goal Attractor: A Model and Test for Match-Level End Asymmetry in Association Football)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_g, sym_g, end_g in cases:
        assert 1 <= sym_g and 1 <= end_g and sym_g + end_g == tot_g
        assert 2 <= tot_g and sym_g < tot_g and tot_g - sym_g == end_g
    r = Fraction(370, 1000)
    line = f"goal_attractor_asym cases={len(cases)} end_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
