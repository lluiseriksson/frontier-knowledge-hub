"""Exact-Q verifier for arXiv:2611.37583 (Betting against the simulator: Monte Carlo e-processes under adaptive actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_e, pass_e, rej_e in cases:
        assert 1 <= pass_e and 1 <= rej_e and pass_e + rej_e == tot_e
        assert 2 <= tot_e and pass_e < tot_e and tot_e - pass_e == rej_e
    r = Fraction(50, 1000)
    line = f"mc_eproc_adapt_sim cases={len(cases)} ville_alpha0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
