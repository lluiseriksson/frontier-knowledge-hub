"""Exact-Q audit for arXiv:2612.00986 (Ruiqi Zhao):
The instance-dependent price of certified Lipschitz optimization:
exact rational verification of Zhao's optimal sampling-game constant C(d) = (d+1)*(d+2) / 2^d:
peaks at d = 1, 2 (C(1) = C(2) = 3) and strictly decreases for EVERY d >= 2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C = [Fraction((d + 1) * (d + 2), 2**d) for d in range(1, 12)]
    assert C[0] == 3 and C[1] == 3 and C[2] == Fraction(5, 2)
    # Strictly decreasing from d = 2 onward: C(d+1) / C(d) = (d + 3) / (2*(d + 1)) < 1 for all d >= 2!
    for i in range(1, len(C) - 1):
        assert C[i + 1] < C[i]
    checks.append(f"certified_lipschitz_opt:C1=C2=3,strict_dec_d2_10=9/9")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CERTIFIED_LIPSCHITZ_OPT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
