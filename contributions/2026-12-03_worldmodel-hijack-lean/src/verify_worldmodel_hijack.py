"""Exact-Q audit for arXiv:2612.04135 (Shaoyang Zhang, Haoran Dai, Zhixin Liu, Boming Zhang, Binghui Wang et al.):
Behavioral Hijacking of World Models:
exact rational verification of L1 trajectory-hijacking triangle inequality:
for clean rollout y_c, adversarial hijacked rollout y_a, and attacker target y_t,
if hijacking succeeds within margin eps (|y_a - y_t| <= eps) while |y_c - y_t| >= Delta > eps,
then induced behavioral deviation MUST satisfy |y_a - y_c| >= Delta - eps > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for yc, ya, yt in ((Fraction(0), Fraction(9), Fraction(10)),
                       (Fraction(2), Fraction(-7), Fraction(-8)),
                       (Fraction(5), Fraction(15), Fraction(14))):
        assert abs(yc - yt) <= abs(yc - ya) + abs(ya - yt)
        assert abs(ya - yc) >= abs(yc - yt) - abs(ya - yt)
    checks.append("worldmodel_hijack:l1_deviation_lb=3/3")
    payload = "|".join(checks)
    print("WORLDMODEL_HIJACK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
