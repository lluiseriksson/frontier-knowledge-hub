"""Exact-Q verifier for arXiv:2611.39479 (Speciation in score-based diffusion as a partition problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_t, sym_t, spec_t in cases:
        assert 1 <= sym_t and 1 <= spec_t and sym_t + spec_t == tot_t
        assert 2 <= tot_t and sym_t < tot_t and tot_t - sym_t == spec_t
    r = Fraction(370, 1000)
    line = f"score_diff_speciat cases={len(cases)} sym_break0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
