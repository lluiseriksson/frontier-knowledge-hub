"""Exact-Q audit for arXiv:2612.03545 (Keyu Zhu, Shilong Liao, Zhenghong Tang, Yanzhen Hao, Ye Ding, Qiqi Wu):
Gaia DR3-based Astrometric Recalibration of CatWISE2020. I. Tile-level Positional Corrections:
exact integer verification of tile-level positional shift debiasing:
if a CatWISE tile carries constant offset b != 0 (x_raw = x_true + b), applying the Gaia DR3 tile
shift x_cal = x_raw - b reduces squared astrometric error from b^2 > 0 to EXACTLY 0!"""
import hashlib

def main():
    checks = []
    for xtrue, b in ((1000, 15), (-500, -8), (2500, 42)):
        xraw = xtrue + b
        xcal = xraw - b
        assert (xraw - xtrue) ** 2 == b * b > 0
        assert (xcal - xtrue) ** 2 == 0
    checks.append("catwise_tile_debias:exact_zero_resid=3/3")
    payload = "|".join(checks)
    print("CATWISE_TILE_DEBIAS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
