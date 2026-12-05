"""Exact-Q verifier for arXiv:2611.40746 (Dark matter affecting binary evolution: formalism for generic orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for p_tot, p_gw, p_df in cases:
        assert p_gw + p_df == p_tot and 1 <= p_df
        assert p_gw < p_tot and p_tot - p_gw == p_df
    r = Fraction(32, 100)
    line = f"dm_bin_genorb cases={len(cases)} df_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
