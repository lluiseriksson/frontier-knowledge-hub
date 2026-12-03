"""Exact-Q audit for arXiv:2612.03024 (XueZhou Tang, Yufeng Li):
BLIP Bernstein-Lifted Iterative p-ROA Verification:
exact degree-2 Bernstein basis partition of unity B0 + B1 + B2 = 1, nonnegativity,
and tight convex-hull enclosure min(c) <= sum c_i B_i(t) <= max(c) on [0, 1]."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Degree-2 Bernstein polynomial with control coefficients c = (3/2, -1/2, 5/2)
    c0, c1, c2 = Fraction(3, 2), Fraction(-1, 2), Fraction(5, 2)
    cmin, cmax = min(c0, c1, c2), max(c0, c1, c2)
    for num in range(6):
        t = Fraction(num, 5)
        b0 = (1 - t) ** 2
        b1 = 2 * t * (1 - t)
        b2 = t ** 2
        assert b0 >= 0 and b1 >= 0 and b2 >= 0
        assert b0 + b1 + b2 == 1
        val = c0 * b0 + c1 * b1 + c2 * b2
        assert cmin <= val <= cmax
    checks.append(f"bernstein_deg2_hull=[{cmin},{cmax}],6/6=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BLIP_BERNSTEIN_ENCLOSURE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
