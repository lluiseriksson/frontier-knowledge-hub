"""Exact-Q audit for arXiv:2612.03661 (Lakshmipriya Arul, Vaithiyanathan Ravichandran):
Convexity radii for starlike functions of order 1/2: extremal Koebe-half function
f(z) = z / (1 - z) exact starlike bound 1/(1+r) > 1/2 & convexity (1-r)/(1+r) > 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Extremal function f(z) = z / (1 - z) in S*(1/2):
    # At z = -r (0 <= r < 1): Re(z f'/f) = 1/(1+r) > 1/2 and Re(1 + z f''/f') = (1-r)/(1+r) > 0
    for num in [0, 1, 2, 3, 4]:
        r = Fraction(num, 5)
        star_val = Fraction(1) / (1 + r)
        conv_val = (1 - r) / (1 + r)
        assert star_val > Fraction(1, 2)
        assert conv_val > 0
        # Exact identity: 2 * star_val - 1 == conv_val!
        assert 2 * star_val - 1 == conv_val
    checks.append("extremal_Sstar_half_5/5:2*star-1==conv")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STARLIKE_HALF_CONVEXITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
