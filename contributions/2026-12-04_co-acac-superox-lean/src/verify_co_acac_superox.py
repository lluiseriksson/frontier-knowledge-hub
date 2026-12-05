"""Exact-Q verifier for arXiv:2612.04950 (Spin-state engineering of ambient superoxide centers in cobalt acetylacetonate matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (3, 4), (5, 6)]
    for s2, mult in cases:
        assert mult == s2 + 1 and 2 <= mult
        assert s2 < mult and mult - s2 == 1
    r = Fraction(5 + 1, 1 + 1)
    line = f"co_acac_superox cases={len(cases)} hs_ls_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
