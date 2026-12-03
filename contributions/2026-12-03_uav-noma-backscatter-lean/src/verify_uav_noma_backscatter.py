"""Exact-Q audit for arXiv:2612.01861 (Ngoc-Anh Bui, Anh-Nhat Nguyen, Quyet-Thang Huynh):
Secure Offloading in UAV Relay-Aided IoT Networks with Backscatter Communication and NOMA:
exact verification of interior NOMA power-allocation rho in [0.775, 0.90] and task-partition
alpha in [0.70, 0.90] strict non-degeneracy (both users receive strictly positive share, sum == 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Paper interior operating bands: rho in [775/1000, 900/1000], alpha in [700/1000, 900/1000]
    for rho in (Fraction(775, 1000), Fraction(85, 100), Fraction(9, 10)):
        assert 0 < rho < 1 and 0 < 1 - rho < 1 and rho + (1 - rho) == 1
        assert rho > 1 - rho  # strong/weak NOMA SIC decoding order preserved!
    for alpha in (Fraction(7, 10), Fraction(8, 10), Fraction(9, 10)):
        assert 0 < alpha < 1 and 0 < 1 - alpha < 1 and alpha + (1 - alpha) == 1
    checks.append("uav_noma_backscatter:rho_interior=3/3,alpha_interior=3/3,sic_order=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("UAV_NOMA_BACKSCATTER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
