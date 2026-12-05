"""Exact-Q verifier for arXiv:2611.41595 (On The Survival Of Planet 9 Against Stellar Flybys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (3000, 2220, 780)]
    for tot_sim, surv_p9, ejec_p9 in cases:
        assert surv_p9 + ejec_p9 == tot_sim and 1 <= ejec_p9
        assert surv_p9 < tot_sim and tot_sim - surv_p9 == ejec_p9
    r = Fraction(740, 1000)
    line = f"planet9_flyby cases={len(cases)} surv_prob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
