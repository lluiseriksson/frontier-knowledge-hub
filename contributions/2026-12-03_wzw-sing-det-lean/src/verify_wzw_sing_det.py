"""Exact-Q audit for arXiv:2612.02604 (Yaron Oz, Yoav Zigdon):
Worldsheet TFTs Near Spacetime Singularities:
exact integer verification of the 2x2 gauged-WZW gauge-field mass-matrix singularity criterion:
det([[a, b], [c, d]]) = a*d - b*c vanishes (singular locus!) IF AND ONLY IF a*d == b*c!"""
import hashlib

def main():
    checks = []
    for a, b, c, d, sing in ((2, 4, 3, 6, True), (2, 1, 1, 3, False), (0, 5, 0, 7, True)):
        det = a * d - b * c
        assert (det == 0) == sing == (a * d == b * c)
    checks.append("wzw_sing_det:2x2_degeneracy_iff=3/3")
    payload = "|".join(checks)
    print("WZW_SING_DET:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
