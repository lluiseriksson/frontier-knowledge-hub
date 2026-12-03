"""Exact-Q audit for arXiv:2612.03190 (Scott Bailey, Lothar Ratschbacher, Hannes Griesser,
Sarah Scholten, Andre Luiten et al.):
On-chip frequency-modulated laser with suppressed residual amplitude modulation:
exact rational verification of Pound-Drever-Hall (PDH) FM-sideband balance & RAM-offset cancellation:
with upper/lower FM sideband amplitudes A_+ = A + M and A_- = A - M (where M is residual amplitude
modulation), the zero-detuning heterodyne beat error is proportional to A_+^2 - A_-^2 == 4 * A * M,
which vanishes IDENTICALLY iff M == 0 (pure phase/frequency modulation -> zero lock-point drift!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact PDH sideband power asymmetry A_+^2 - A_-^2 == 4 * A * M:
    A = Fraction(3, 2)
    for M in (Fraction(0), Fraction(1, 100), Fraction(-1, 50), Fraction(1, 10)):
        ap, am = A + M, A - M
        err = ap * ap - am * am
        assert err == 4 * A * M
        assert (err == 0) == (M == 0)
    checks.append("fm_laser_ram:pdh_sideband_asym=4/4,ram_zero_iff=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FM_LASER_RAM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
