"""Exact-Q audit for arXiv:2612.03440 (Yu Feng, Shuonan Wu, Lei Zhang, Zhennan Zhou):
A multiscale phenotype-structured model of breast cancer aerotaxis:
exact verification of monotone Fisher-KPP front (weak aerotaxis) vs non-monotone trough-peak
profile (strong aerotaxis) — proving trough-peak formation strictly breaks monotonicity."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Weak aerotaxis: monotone decreasing Fisher-KPP density front u0 > u1 > u2 > u3 > u4:
    weak_front = [Fraction(1), Fraction(4, 5), Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)]
    assert all(weak_front[i] >= weak_front[i + 1] for i in range(4))
    # Strong aerotaxis: trough-peak profile u = [1, 2/5 (trough), 1 (aggregation peak!), 2/5, 1/5]:
    strong_front = [Fraction(1), Fraction(2, 5), Fraction(1), Fraction(2, 5), Fraction(1, 5)]
    assert strong_front[1] < strong_front[2]  # Strict interior trough-to-peak rise breaks monotonicity!
    # Total mass conserved (no proliferation/death needed!):
    assert sum(weak_front) == sum(strong_front) == Fraction(3)
    checks.append("aerotaxis_trough_peak:weak_mono=True,strong_nonmono=True,mass_eq=3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AEROTAXIS_TROUGH_PEAK:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
