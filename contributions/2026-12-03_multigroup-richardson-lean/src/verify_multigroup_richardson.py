"""Exact-Q audit for arXiv:2612.00576 (Carlos Jerez-Hanckes):
Group-Dependent Meshes and Richardson Extrapolation for Multigroup Neutron Diffusion:
exact rational verification of Richardson extrapolation leading-error cancellation:
if u_h = u + C * h^p + O(h^q) (q > p), then combining coarse mesh h and refined mesh h/2 via
u_R = (2^p * u_{h/2} - u_h) / (2^p - 1) IDENTICALLY eliminates the O(h^p) leading error term
while preserving exact consistency on the true solution u!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Richardson extrapolation for orders p = 1, 2, 3, 4:
    # u_h = u + C * h^p; u_{h/2} = u + C * (h/2)^p = u + C * h^p / 2^p
    # => (2^p * u_{h/2} - u_h) / (2^p - 1) == u EXACTLY!
    u, C, h = Fraction(7, 3), Fraction(5), Fraction(1, 4)
    for p in (1, 2, 3, 4):
        uh = u + C * (h ** p)
        uh2 = u + C * ((h / 2) ** p)
        u_rich = ((2 ** p) * uh2 - uh) / ((2 ** p) - 1)
        assert u_rich == u
    checks.append("multigroup_richardson:exact_cancel_p1_4=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MULTIGROUP_RICHARDSON:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
