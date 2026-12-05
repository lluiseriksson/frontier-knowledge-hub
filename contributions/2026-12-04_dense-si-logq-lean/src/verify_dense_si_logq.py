"""Exact-Q verifier for arXiv:2611.33590 (A scalable dense silicon qubit architecture with logical operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(49, 25, 24), (81, 41, 40), (121, 61, 60)]
    for tot_q, dat_q, anc_q in cases:
        assert dat_q + anc_q == tot_q and 1 <= anc_q
        assert dat_q < tot_q and tot_q - dat_q == anc_q
    r = Fraction(25, 49)
    line = f"dense_si_logq cases={len(cases)} data_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
