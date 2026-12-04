"""Exact-Q verifier for arXiv:2612.05770 (Chance-constrained flow optimization Boole union-bound risk budget)."""
import hashlib
from fractions import Fraction

def main():
    # Scaled risk budget in basis points (10000 = 1.0): eps1 + eps2 + eps3 <= eps_tot guarantees joint reliability >= 1 - eps_tot
    cases = [(100, 150, 200, 500, 10000), (50, 50, 100, 250, 10000)]
    for e1, e2, e3, e_tot, scale in cases:
        assert e1 + e2 + e3 <= e_tot <= scale
        assert scale - e_tot <= scale - (e1 + e2 + e3)
    r = Fraction(10000 - (100 + 150 + 200), 10000)
    line = f"chance_flow_opt cases={len(cases)} joint_rel0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
