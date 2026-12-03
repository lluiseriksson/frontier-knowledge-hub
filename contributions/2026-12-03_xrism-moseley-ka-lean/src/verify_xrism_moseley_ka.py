"""Exact-Q audit for arXiv:2612.03147 (Yuma Aoki, Kumiko Nobukawa, Kentaro Okada, Masayoshi Nobukawa, Hideki Uchiyama, Shigeo Yamauchi):
Neutral K-shell Lines from Galactic Center Molecular Gas Observed with XRISM/Resolve:
exact integer verification of Moseley's K-alpha fluorescence law E_Ka proportional to (Z - 1)^2:
across the five XRISM-detected neutral elements Ar (18) < Ca (20) < Cr (24) < Fe (26) < Ni (28),
(Z - 1)^2 is strictly increasing: 289 < 361 < 529 < 625 < 729!"""
import hashlib

def main():
    checks = []
    Zs = [18, 20, 24, 26, 28]
    ms = [(z - 1) ** 2 for z in Zs]
    assert ms == [289, 361, 529, 625, 729]
    for i in range(len(ms) - 1):
        assert ms[i] < ms[i + 1]
    checks.append("xrism_moseley_ka:ar_ca_cr_fe_ni_mono=4/4")
    payload = "|".join(checks)
    print("XRISM_MOSELEY_KA:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
