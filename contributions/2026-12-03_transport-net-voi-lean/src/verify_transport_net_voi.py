"""Exact-Q audit for arXiv:2612.03205 (Lukai Li, Mattia Solla, Yueyue Fan, Johannes O. Royset):
Optimal design and adaptive operation of transportation networks under incomplete information:
exact Value-of-Information (VOI) inequality E[min_y c(y, xi)] <= min_y E[c(y, xi)]."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Two demand scenarios with probabilities p1 = 2/5, p2 = 3/5; two traffic policies y in {0, 1}
    p1, p2 = Fraction(2, 5), Fraction(3, 5)
    c = ((Fraction(4), Fraction(9)), (Fraction(10), Fraction(3)))  # c[policy][scenario]
    # Static (no sensor) best expected cost: min_y (p1*c[y][0] + p2*c[y][1])
    static_opt = min(p1 * c[y][0] + p2 * c[y][1] for y in (0, 1))
    # Adaptive (sensor-informed) expected cost: p1*min_y c[y][0] + p2*min_y c[y][1]
    adaptive_opt = p1 * min(c[0][0], c[1][0]) + p2 * min(c[0][1], c[1][1])
    voi = static_opt - adaptive_opt
    assert adaptive_opt == Fraction(17, 5) < Fraction(29, 5) == static_opt and voi == Fraction(12, 5) > 0
    checks.append(f"transport_voi:adapt={adaptive_opt}<static={static_opt},VOI={voi}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TRANSPORT_NET_VOI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
