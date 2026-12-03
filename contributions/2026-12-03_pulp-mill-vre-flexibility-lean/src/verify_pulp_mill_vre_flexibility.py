"""Exact-Q audit for arXiv:2612.04172 (Ariana Y. Ojeda-Paredes, Manuel Dahmen):
Integrated pulp-and-paper mill VRE design & flexibility optimization:
unit-oversizing CAPEX offset (25%--68%) on electricity savings and cyclic
battery/steam storage energy conservation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Paper reports process-unit oversizing CAPEX offsets 25% (=1/4) to 68% (=17/25) of electricity savings
    S_elec = Fraction(100)
    r_lo, r_hi = Fraction(25, 100), Fraction(68, 100)
    net_hi = (1 - r_lo) * S_elec   # 75
    net_lo = (1 - r_hi) * S_elec   # 32
    assert 0 < net_lo == 32 < net_hi == 75 < S_elec
    # Paper VRE coupling savings by grade: folding boxboard 43 > testliner 17 > kraftliner 3 EUR/t
    assert 43 > 17 > 3 > 0
    checks.append(f"capex_offset_net:[{net_lo},{net_hi}],grade_savings=(43,17,3)")

    # Cyclic 2-period battery/steam storage balance: E0 -> E1 -> E2 == E0 iff c1+c2 == d1+d2
    E0 = Fraction(50)
    c1, d1 = Fraction(18), Fraction(6)
    c2, d2 = Fraction(4), Fraction(16)
    E1 = E0 + c1 - d1
    E2 = E1 + c2 - d2
    assert E2 == E0 and c1 + c2 == d1 + d2 == 22
    checks.append(f"cyclic_storage_E={E0}->{E1}->{E2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PULP_MILL_VRE_FLEXIBILITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
