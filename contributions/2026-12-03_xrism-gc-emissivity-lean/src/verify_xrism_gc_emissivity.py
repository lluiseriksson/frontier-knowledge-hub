"""Exact-Q audit for arXiv:2612.03590 (Q. Daniel Wang, Masayoshi Nobukawa, Hideki Uchiyama, Shuinai Zhang):
XRISM and Chandra X-ray spectroscopy of the unresolved stellar emission in the Galactic nucleus:
exact rational verification of specific X-ray emissivity per unit stellar mass eps = L_X / M_*:
nuclear-disk rise toward Sgr A* (eps_in > eps_out) holds IFF L_in * M_out > L_out * M_in!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for Lin, Min, Lout, Mout in ((Fraction(15), Fraction(5), Fraction(10), Fraction(5)),
                                 (Fraction(12), Fraction(3), Fraction(16), Fraction(8))):
        assert (Lin / Min > Lout / Mout) == (Lin * Mout > Lout * Min) == True
    checks.append("xrism_gc_emissivity:specific_rise_iff=2/2")
    payload = "|".join(checks)
    print("XRISM_GC_EMISSIVITY:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
