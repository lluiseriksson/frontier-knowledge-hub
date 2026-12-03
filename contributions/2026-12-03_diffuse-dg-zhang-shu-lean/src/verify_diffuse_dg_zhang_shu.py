"""Exact-Q audit for arXiv:2612.02913 (Jielin Yang, Guosheng Fu):
Diffuse-interface DG for two-way coupled rigid bodies in compressible inviscid flow:
exact Zhang-Shu positivity-preserving limiter convex combination and volume-fraction
partition alpha_fluid + alpha_solid = 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Volume fraction partition: alpha_s = 3/8 -> alpha_f = 5/8
    alpha_s = Fraction(3, 8)
    alpha_f = 1 - alpha_s
    assert 0 <= alpha_s <= 1 and 0 <= alpha_f <= 1 and alpha_s + alpha_f == 1
    # Zhang-Shu positivity-preserving limiter: u_lim = theta * u_node + (1 - theta) * u_bar
    # If u_bar > 0 and u_node < 0, choose theta = u_bar / (u_bar - u_node) in (0, 1) -> u_lim == 0 >= 0!
    u_bar = Fraction(5, 4)
    u_node = Fraction(-3, 4)
    theta = u_bar / (u_bar - u_node)
    assert 0 < theta == Fraction(5, 8) < 1
    u_lim = theta * u_node + (1 - theta) * u_bar
    assert u_lim == 0
    # Any smaller theta' <= theta keeps u_lim' >= 0 strictly!
    theta_safe = Fraction(1, 2)
    assert theta_safe * u_node + (1 - theta_safe) * u_bar == Fraction(1, 4) > 0
    checks.append(f"zhang_shu_lim:theta*={theta},u_safe={Fraction(1,4)}>0")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DIFFUSE_DG_ZHANG_SHU:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
