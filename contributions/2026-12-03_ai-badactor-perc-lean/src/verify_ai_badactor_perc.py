"""Exact-Q audit for arXiv:2612.00858 (Neil F. Johnson, Frank Yingjie Huo, Dylan J. Restrepo, Richard F. Sear):
Uncontrollability of AIs operating in the bad-actor ecosystem:
exact integer verification of percolation / branching supercritical resilience under incomplete moderation:
removing fraction r < 1 - 1/R_0 of nodes from a coordination network with branching factor R_0 > 1
leaves effective reproduction R_eff = (1 - r) * R_0 > 1 (supercritical persistence & rapid regrowth!),
so containment strictly requires removal fraction r > 1 - 1/R_0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact supercritical percolation/moderation threshold r_crit = 1 - 1 / R_0:
    for R0 in (Fraction(2), Fraction(4), Fraction(5), Fraction(10)):
        r_crit = 1 - Fraction(1) / R0
        # Sub-threshold moderation r = r_crit / 2 leaves R_eff > 1 (uncontrolled supercritical persistence!):
        r_sub = r_crit / 2
        assert (1 - r_sub) * R0 > 1
        # Exact threshold gives R_eff == 1:
        assert (1 - r_crit) * R0 == 1
        # Super-threshold moderation gives R_eff < 1:
        r_sup = (1 + r_crit) / 2
        assert (1 - r_sup) * R0 < 1
    checks.append("ai_badactor_perc:supercrit_persist=4/4,thresh_exact=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AI_BADACTOR_PERC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
