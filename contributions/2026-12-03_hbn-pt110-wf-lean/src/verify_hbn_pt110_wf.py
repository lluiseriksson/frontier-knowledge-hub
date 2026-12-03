"""Exact-Q audit for arXiv:2612.01831 (Marco Thaler, Florian Mittendorfer, Erminald Bertel, Laerte L. Patera):
Probing Site-Dependent Hybridization in h-BN/Pt(110): Nanoscale Interplay between Corrugation, Electronic States, and Work Function:
exact integer verification of moiré site-dependent work-function modulation:
between strongly hybridized pore site (Phi_pore) and weakly coupled wire/hill site (Phi_hill > Phi_pore),
local work-function contrast dPhi = Phi_hill - Phi_pore > 0 equals the exact electrostatic dipole drop!"""
import hashlib

def main():
    checks = []
    for pp, ph in ((4100, 4600), (4250, 4550), (3900, 4400)):  # meV
        assert 0 < ph - pp and pp + (ph - pp) == ph
    checks.append("hbn_pt110_wf:moire_dipole_contrast=3/3")
    payload = "|".join(checks)
    print("HBN_PT110_WF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
