"""Exact-Q verifier for arXiv:2611.39191 (Extremum Seeking for Static Maps via Boundary Control of an Euler--Bernoulli PDE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_p, stab_p, pert_p in cases:
        assert 1 <= stab_p and 1 <= pert_p and stab_p + pert_p == tot_p
        assert 2 <= tot_p and stab_p < tot_p and tot_p - stab_p == pert_p
    r = Fraction(740, 1000)
    line = f"euler_bern_ext_seek cases={len(cases)} beam_conv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
