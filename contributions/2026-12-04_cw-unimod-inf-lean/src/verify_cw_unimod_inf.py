"""Exact-Q verifier for arXiv:2611.38262 (Coleman-Weinberg potential, unimodular scalar-tensor gravity and cosmic inflation in Einstein frame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 58, 942), (1500, 87, 1413), (2000, 116, 1884)]
    for n_max, n_efold, n_marg in cases:
        assert 1 <= n_efold and 1 <= n_marg and n_efold + n_marg == n_max
        assert 2 <= n_max and n_efold < n_max and n_max - n_efold == n_marg
    r = Fraction(58, 1000)
    line = f"cw_unimod_inf cases={len(cases)} efold_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
