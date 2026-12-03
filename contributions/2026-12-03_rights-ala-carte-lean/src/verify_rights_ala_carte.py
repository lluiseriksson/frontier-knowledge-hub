"""Exact-Q audit for arXiv:2612.02510 (Toke Aidt, Margarita Gatsou, Alastair Langtry, Timo Wochner):
Rights a la Carte:
exact rational verification of elite fiscal unbundling & property-rights investment threshold:
with gross project return R > cost C and tax/expropriation rate tau in [0, 1], a non-elite agent
invests iff net return (1 - tau)*R >= C (i.e. tau <= 1 - C/R):
1. Under full expropriation (tau == 1), investment fails (0 < C) -> elite fiscal revenue == 0;
2. Under committed property rights (0 < tau <= 1 - C/R), agent invests AND elite collects strictly
   positive tax revenue tau * R > 0 (maximizing elite revenue at tau* == 1 - C/R with rev* == R - C > 0!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    R, C = Fraction(100), Fraction(40)  # project return 100, cost 40 -> surplus R - C = 60
    tau_star = 1 - C / R  # 3/5
    assert (1 - tau_star) * R == C
    # For tau <= tau_star: agent invests -> elite gets tau * R <= R - C;
    # For tau > tau_star (e.g. expropriation tau = 1): agent does NOT invest -> elite gets 0!
    for tau in (Fraction(1, 5), Fraction(2, 5), tau_star):
        assert (1 - tau) * R >= C
        rev = tau * R
        assert 0 < rev <= R - C
    assert tau_star * R == R - C == Fraction(60)
    for tau in (Fraction(7, 10), Fraction(1)):
        assert (1 - tau) * R < C  # no investment -> 0 revenue!
    checks.append("rights_ala_carte:commit_opt_rev60=1/1,exprop_collapse=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RIGHTS_ALA_CARTE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
