"""Exact-Q audit for arXiv:2612.04086 (Gladilovich, Migdisov, Sabluk, Maleeva):
Fluxonium microwave-driven state transfer: ground-branch amplitude deficit in
arbitrary-state process fidelity & Horodecki/Nielsen F_avg = (2*F_ent + 1)/3."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Paper reports excitation transfer fidelity ~ 99.977% vs phase-corrected
    # arbitrary-state process fidelity ~ 99.810% due to ground-branch leakage.
    # Model amplitudes a1 = 9999/10000 (excitation), a0 = 9981/10000 (ground branch)
    a1 = Fraction(9999, 10000)
    a0 = Fraction(9981, 10000)
    f_ent = ((a0 + a1) / 2) ** 2
    f_avg = (2 * f_ent + 1) / 3
    assert f_ent < a1**2 < 1
    assert f_ent < f_avg < 1
    assert 3 * f_avg == 2 * f_ent + 1
    checks.append(f"f_ent={f_ent},f_avg={f_avg},gap_vs_exc={a1**2 - f_ent}")

    # Perfect excitation transfer a1 = 1 with imperfect ground branch a0 = 19/20:
    # Process fidelity = (39/40)^2 = 1521/1600 < 1 (deficit = 79/1600 > 0)
    f_imp = ((Fraction(19, 20) + Fraction(1)) / 2) ** 2
    assert f_imp == Fraction(1521, 1600) and 1 - f_imp == Fraction(79, 1600) > 0
    checks.append(f"ground_leakage_deficit={1 - f_imp}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FLUXONIUM_STATE_TRANSFER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
