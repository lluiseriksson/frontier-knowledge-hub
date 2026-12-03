"""Exact-Q audit for arXiv:2612.03614 (Mohaned Chraiti, Ozgur Ercetin, Ali Ghrayeb):
Mobile mmWave beam coherence time under inter-path differential Doppler:
exact coherent-to-destructive beamforming gain drop 4*a1*a2 even with zero
angular misalignment."""
from fractions import Fraction
import hashlib

def two_path_power(a1: Fraction, a2: Fraction, cos_dphi: Fraction) -> Fraction:
    return a1**2 + a2**2 + 2 * a1 * a2 * cos_dphi

def main():
    checks = []
    # Two multipath components with aligned beam angles, amplitudes a1 = 4/5, a2 = 3/5
    a1, a2 = Fraction(4, 5), Fraction(3, 5)
    p_in = two_path_power(a1, a2, Fraction(1))     # (7/5)^2 = 49/25
    p_quad = two_path_power(a1, a2, Fraction(0))   # 16/25 + 9/25 = 1
    p_anti = two_path_power(a1, a2, Fraction(-1))  # (1/5)^2 = 1/25
    assert p_in == Fraction(49, 25) and p_quad == 1 and p_anti == Fraction(1, 25)
    assert p_in - p_anti == 4 * a1 * a2 == Fraction(48, 25)
    # Power collapse ratio 49x purely from inter-path differential Doppler!
    assert p_in / p_anti == 49
    checks.append(f"power:in={p_in},quad={p_quad},anti={p_anti},ratio={p_in/p_anti}")

    # Equal-power two-path complete nulling (a1 = a2 = 1 -> p_in = 4, p_anti = 0)
    assert two_path_power(Fraction(1), Fraction(1), Fraction(-1)) == 0
    checks.append("equal_path_anti_phase_null=0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MMWAVE_DIFF_DOPPLER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
