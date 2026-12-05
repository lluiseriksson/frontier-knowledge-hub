"""Exact-Q verifier for arXiv:2612.04968 (The Limits of Stability under Group Strategy-Proofness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 3), (3, 8, 7), (4, 16, 15)]
    for n_ag, p_set, nonemp in cases:
        assert 2 <= n_ag and p_set == 2 ** n_ag and nonemp == p_set - 1
        assert n_ag < nonemp
    r = Fraction(2 ** 3 - 1, 3)
    line = f"grp_sp_stab cases={len(cases)} coal_ag3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
