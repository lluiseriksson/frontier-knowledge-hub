"""Exact-Q audit for arXiv:2612.00153 (Haoting Xu, Etienne B.-Blanchet, Hae-Young Kee):
Determining the Pauli limit in UTe2 from momentum-dependent g-factor:
exact rational verification of the generalized Clogston-Chandrasekhar Pauli paramagnetic limit
H_P(g) = (2 / g) * H_P0 (where H_P0 is the free-electron g == 2 Pauli limit):
whenever strong spin-orbit coupling reduces the effective g-factor to 0 < g < 2, the true Pauli
limit H_P(g) STRICTLY EXCEEDS the conventional free-electron value H_P0 (so H_c2 > H_P0 alone
does NOT automatically prove spin-triplet pairing without measuring g(k)!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    hp0 = Fraction(3)  # baseline free-electron g=2 Pauli limit (Tesla)
    # Reduced effective g-factors 0 < g < 2 strictly raise H_P(g) = (2/g)*H_P0 > H_P0:
    gs = [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]
    hps = [(2 / g) * hp0 for g in gs]
    assert hps == [Fraction(12), Fraction(6), Fraction(4), Fraction(3)]
    for i in range(len(hps) - 1):
        assert hps[i] > hps[i + 1] >= hp0
    checks.append("ute2_pauli_gfac:reduced_g_raises_hp=3/3,g2_baseline=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("UTE2_PAULI_GFAC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
