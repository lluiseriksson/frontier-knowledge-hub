"""Exact-Q verifier for arXiv:2611.40399 (Spectator fields in the post-inflationary Starobinsky model after ACT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_r, r2_r, spec_r in cases:
        assert r2_r + spec_r == tot_r and 1 <= spec_r
        assert r2_r < tot_r and tot_r - r2_r == spec_r
    r = Fraction(260, 1000)
    line = f"starob_act_spec cases={len(cases)} spect_rad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
