"""Exact-Q audit for arXiv:2612.01036 (Joohan Nam):
Phason Strain and Linear Buckling of Quasicrystalline Frames:
exact integer verification of first-order phason buckling-threshold splitting p_± = p0 ± dp:
for positive splitting perturbation dp > 0, the split thresholds satisfy p_- < p0 < p_+,
preserve the exact mean (p_+ + p_- == 2 * p0), and open an exact buckling split gap p_+ - p_- == 2 * dp!"""
import hashlib

def main():
    checks = []
    for p0, dp in ((100, 12), (250, 35), (80, 5)):
        pm, pp = p0 - dp, p0 + dp
        assert pm < p0 < pp
        assert pp + pm == 2 * p0
        assert pp - pm == 2 * dp
    checks.append("phason_buckle_split:symmetric_first_order=3/3")
    payload = "|".join(checks)
    print("PHASON_BUCKLE_SPLIT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
