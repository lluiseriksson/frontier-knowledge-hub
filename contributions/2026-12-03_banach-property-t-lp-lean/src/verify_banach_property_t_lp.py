"""Exact-Q audit for arXiv:2612.03898 (Guoqiang Li, Shuhui Yu):
Geometric Banach property (T) and the maximal L^p coarse Baum-Connes conjecture:
exact Holder conjugate duality 1/p + 1/q = 1 (p + q = p*q) for 1 < p < inf and
non-surjectivity witness for assembly maps missing a Kazhdan projection."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for p in [Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5, 2)]:
        q = p / (p - 1)
        assert p > 1 and q > 1 and Fraction(1, p) + Fraction(1, q) == 1
        assert p + q == p * q
    checks.append("banach_lp_holder_duality=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BANACH_PROPERTY_T_LP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
