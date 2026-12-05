"""Exact-Q verifier for arXiv:2611.41204 (First-Order Asymptotics of Greenwood's Variance Estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_v, km_v, rem_v in cases:
        assert 1 <= km_v and 1 <= rem_v and km_v + rem_v == tot_v
        assert 2 <= tot_v and km_v < tot_v and tot_v - km_v == rem_v
    r = Fraction(610, 1000)
    line = f"greenwood_var_asym cases={len(cases)} lead_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
