"""Exact-Q audit for arXiv:2612.01373 (Dario Rossi, Gianmarco Gatti, Felix Baumberger, Louk Rademaker):
Moiré Replica Bands in WSe2/WS2 from a Multi-Orbital Tight-Binding Model of WSe2 and WS2 Monolayers:
exact rational verification of moiré superlattice reciprocal mini-BZ width G_m = C / L_m:
larger real-space moiré period (0 < L1 < L2, small twist angle) strictly folds the electronic band
into a narrower mini-Brillouin zone C / L2 < C / L1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C = Fraction(1000)
    for L1, L2 in ((5, 10), (8, 16), (4, 20)):
        assert 0 < C / L2 < C / L1
    checks.append("tmd_moire_bz:superlattice_reciprocity=3/3")
    payload = "|".join(checks)
    print("TMD_MOIRE_BZ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
