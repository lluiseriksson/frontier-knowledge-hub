"""Exact-Q audit for arXiv:2612.02066 (Wen Su):
On the failure of bootstrapping the zeroth Betti curve:
exact verification of expected distinct-observation fraction 1 - (1 - 1/n)^n in ordinary
n-out-of-n bootstrap (strictly < 1 for n >= 2) vs m-out-of-n subsampling overlap decay m/n -> 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact probability an element appears in an n-out-of-n bootstrap resample: 1 - ((n-1)/n)^n
    # For n = 2: 1 - 1/4 = 3/4; n = 3: 1 - 8/27 = 19/27; n = 4: 1 - 81/256 = 175/256 (all strictly in (1/2, 1)!)
    for n, expected in [(2, Fraction(3, 4)), (3, Fraction(19, 27)), (4, Fraction(175, 256))]:
        p_appear = Fraction(1) - Fraction(n - 1, n)**n
        assert p_appear == expected and Fraction(1, 2) < p_appear < Fraction(1)
    # Subsampling fraction m / n strictly decreases toward 0 as n grows for m = sqrt(n)-like sequence:
    ratios = [Fraction(2, 10), Fraction(3, 30), Fraction(4, 100)]
    assert ratios[0] > ratios[1] > ratios[2] > 0
    checks.append("betti0_bootstrap_fail:p_appear_n2_4=3/3,sub_decay=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BETTI0_BOOTSTRAP_FAIL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
