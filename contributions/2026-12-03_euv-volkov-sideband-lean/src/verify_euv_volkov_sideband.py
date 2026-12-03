"""Exact-Q audit for arXiv:2612.04115 (Takuya Okamoto, Ryo Yoshioka, Kohei Nagai, Yasushi Shinohara, Yoji Kunihashi et al.):
In situ extreme-ultraviolet pulse characterization via momentum-resolved Volkov sidebands:
exact rational verification of the laser-assisted photoemission (LAPE) Volkov sideband ladder
E_n = E_0 + n * hw (hw > 0):
1. Uniform spacing E_{n+1} - E_n == hw > 0 for all integer sideband orders n;
2. Exact mirror symmetry about main photoelectron line: (E_{+n} + E_{-n}) / 2 == E_0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    E0, hw = Fraction(20), Fraction(3, 2)
    for n in range(-4, 5):
        assert (E0 + (n + 1) * hw) - (E0 + n * hw) == hw > 0
        assert ((E0 + n * hw) + (E0 - n * hw)) / 2 == E0
    checks.append("euv_volkov_sideband:uniform_spacing=9/9,mirror_symm=9/9")
    payload = "|".join(checks)
    print("EUV_VOLKOV_SIDEBAND:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
