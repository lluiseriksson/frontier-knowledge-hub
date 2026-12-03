"""Exact-Q audit for arXiv:2612.03460 (Haotian Ding):
Opaque geoblocking, perceived ban risk, stealth-tool switching threshold,
and the opacity enforcement paradox (fewer attempts yet higher successful access)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Cheap tool: price p1=1, detection d1=1/2 (success s1=1/2)
    # Stealth tool: price p2=3, detection d2=1/10 (success s2=9/10)
    p1, d1 = Fraction(1), Fraction(1, 2)
    p2, d2 = Fraction(3), Fraction(1, 10)
    s1, s2 = 1 - d1, 1 - d2

    # Switching valuation threshold: (d1 - d2)*(v + B) = p2 - p1 => v*(B) = (p2 - p1)/(d1 - d2) - B
    def v_switch(B): return (p2 - p1) / (d1 - d2) - B
    v_low_B = v_switch(Fraction(1))   # 2 / (2/5) - 1 = 4
    v_hi_B  = v_switch(Fraction(3))   # 5 - 3 = 2
    assert v_low_B == 4 and v_hi_B == 2 and v_hi_B < v_low_B
    checks.append(f"v_switch:B=1->{v_low_B},B=3->{v_hi_B}")

    # Opacity paradox: transparent regime has N0 = 100 attempts all on cheap tool (s1 = 1/2)
    # -> 50 successful accesses.
    # Opaque regime deters 30% of users (Ns = 70 < 100 attempts) but shifts them to stealth tool (s2 = 9/10)
    # -> 63 successful accesses > 50!
    acc_transp = Fraction(100) * s1
    acc_opaque = Fraction(70) * s2
    assert 70 < 100 and acc_opaque == 63 > 50 == acc_transp
    checks.append(f"opacity_paradox:attempts=100->70,success={acc_transp}->{acc_opaque}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("OPAQUE_GEOBLOCKING_PARADOX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
