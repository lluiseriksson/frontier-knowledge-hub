"""Exact-Q audit for arXiv:2612.00970 (Jooya Wong, Genliang Liu, Huaizhi Cao):
When GPU Price Measures Disagree: A Multi-Source Analysis of Benchmark Sensitivity:
exact rational verification of exact index-number sign reversal:
identical GPU rental quotes at t=0 and t=1 can yield a STRICTLY DECREASING unweighted mean
while simultaneously yielding a STRICTLY INCREASING weighted / median / Laspeyres index!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact constructive witness of opposite GPU price trends on IDENTICAL quotes!
    # 3 GPU tiers (old, mid, flagship):
    p0 = [Fraction(1), Fraction(4), Fraction(10)]   # t = 0 quotes ($/hr)
    p1 = [Fraction(2), Fraction(5), Fraction(7)]    # t = 1 quotes ($/hr)
    # Unweighted arithmetic mean: (1+4+10)/3 = 5.0 -> (2+5+7)/3 = 14/3 < 5.0 (CHEAPER!)
    mean0 = sum(p0) / 3
    mean1 = sum(p1) / 3
    assert mean1 < mean0
    # Median quote: 4 -> 5 (DEARER!)
    assert sorted(p1)[1] > sorted(p0)[1]
    # Volume-weighted index with weights [5, 4, 1] (most rentals in budget+mid tiers):
    w = [5, 4, 1]
    w0 = sum(wi * pi for wi, pi in zip(w, p0)) / sum(w)
    w1 = sum(wi * pi for wi, pi in zip(w, p1)) / sum(w)
    assert w1 > w0  # 37/10 > 31/10 (DEARER!)
    checks.append("gpu_price_reversal:mean_down=14/3<5,median_up=5>4,widx_up=37/10>31/10")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GPU_PRICE_REVERSAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
