"""Exact-Q audit for arXiv:2612.02706 (Hadrien Paugnat, Michael N. Martinez, Tommaso Treu, Anna M. Nierenberg, Jessica R. Lu et al.):
Strongly lensed quasar science with the Keck All-sky Precision Adaptive-optics system:
exact rational verification of strong-lensing time-delay cosmography reciprocity H0 * dt == C_lens:
at fixed lens-model Fermat potential C_lens > 0, longer measured time delay (dt2 > dt1 > 0) implies
strictly lower inferred Hubble constant H0(dt2) < H0(dt1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Clens = Fraction(7000)  # km/s/Mpc * days
    dt1, dt2 = Fraction(100), Fraction(105)
    H1, H2 = Clens / dt1, Clens / dt2
    assert 0 < H2 < H1 and H1 * dt1 == H2 * dt2 == Clens
    checks.append("keck_tdcosmo_h0:delay_h0_reciprocity=1/1")
    payload = "|".join(checks)
    print("KECK_TDCOSMO_H0:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
