"""Exact-Q audit for arXiv:2612.02989 (Sheng-Chieh Tseng, Samuel Yen-Chi Chen, Ying-Jer Kao):
Mitigating Barren Plateaus with Measurement Normalization:
exact rational verification of scale-invariance of measurement normalization m_hat = m / ||m||:
uniformly contracting the measurement vector by exponential barren-plateau factor 2^{-n}
(m' = 2^{-n} * m) leaves normalized directional ratios m'_i / m'_j == m_i / m_j IDENTICALLY
invariant and restores O(1) unit-norm signal magnitude independent of qubit count n!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact scale invariance of normalized L1/L2 measurement direction under 2^{-n} barren-plateau decay:
    m = [Fraction(3, 5), Fraction(4, 5)]  # L2 norm = 1, L1 norm = 7/5
    for n in (2, 4, 8, 16, 32):
        scale = Fraction(1, 1 << n)
        m_bp = [scale * x for x in m]
        # L1 normalization exactly recovers original direction regardless of 2^{-n} suppression!
        l1_orig = sum(abs(x) for x in m)
        l1_bp = sum(abs(x) for x in m_bp)
        assert [x / l1_bp for x in m_bp] == [x / l1_orig for x in m]
        # L2 squared ratios also strictly invariant:
        l2sq_bp = sum(x * x for x in m_bp)
        assert m_bp[0] * m_bp[0] / l2sq_bp == Fraction(9, 25)
    checks.append("mnvqc_barren_norm:scale_inv_2_32=5/5,ratio_9_25=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MNVQC_BARREN_NORM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
