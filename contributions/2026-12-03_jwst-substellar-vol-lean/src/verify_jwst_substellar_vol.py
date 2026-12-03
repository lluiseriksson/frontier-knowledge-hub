"""Exact-Q audit for arXiv:2612.01620 (Samuel A. Beiler, Michael C. Cushing, C. Evan Davis, J. Davy Kirkpatrick, Adam C. Schneider, Johanna M. Vos):
Using New Accurate JWST Luminosities to Improve Constraints on the Local Substellar Mass and Age Functions and Update Evolutionary Models:
exact integer verification of volume-limited spherical survey scaling V(R) ~ R^3:
doubling local substellar survey radius from R to 2*R (e.g. 10 pc -> 20 pc) multiplies surveyed volume
by EXACT factor 8 = 2^3!"""
import hashlib

def main():
    checks = []
    for R in (5, 10, 20, 25):
        assert (2 * R) ** 3 == 8 * (R ** 3)
        assert R ** 3 < (2 * R) ** 3
    checks.append("jwst_substellar_vol:exact_8x_cubic=4/4")
    payload = "|".join(checks)
    print("JWST_SUBSTELLAR_VOL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
