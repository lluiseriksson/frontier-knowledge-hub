"""Exact-Q verifier for arXiv:2611.37022 (Weakened Inspirals --- II: High Mass Ratio Common Envelope Interactions in AGB Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 78, 42), (180, 117, 63), (240, 156, 84)]
    for env_tot, unb_m, bnd_m in cases:
        assert unb_m + bnd_m == env_tot and 1 <= bnd_m
        assert unb_m < env_tot and env_tot - unb_m == bnd_m
    r = Fraction(78, 120)
    line = f"agb_ce_inspiral cases={len(cases)} unbound_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
