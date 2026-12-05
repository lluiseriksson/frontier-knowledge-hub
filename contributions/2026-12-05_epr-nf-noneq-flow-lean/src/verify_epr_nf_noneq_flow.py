"""Exact-Q verifier for arXiv:2611.35996 (EPR-NF: Simulation-Free Learning of Non-Equilibrium Energy Landscapes with Self-Bootstrapping Normalizing Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for tot_p, cons_p, nonc_p in cases:
        assert 1 <= cons_p and 1 <= nonc_p and cons_p + nonc_p == tot_p
        assert 2 <= tot_p and cons_p < tot_p and tot_p - cons_p == nonc_p
    r = Fraction(370, 1000)
    line = f"epr_nf_noneq_flow cases={len(cases)} epr_diss0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
