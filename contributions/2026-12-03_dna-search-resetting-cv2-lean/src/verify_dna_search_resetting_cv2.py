"""Exact-Q audit for arXiv:2612.03103 (Jitin Rajoria, Arnab Pal):
Intermittent target search on DNA with broad sliding-time distributions:
exact Pal-Reuveni resetting-advantage fluctuation criterion CV^2 = Var(T)/E[T]^2 > 1
<=> E[T^2] > 2 * E[T]^2, verified on a broad two-scale sliding-time distribution."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Broad sliding-time distribution: fast slide t1 = 1 (prob 3/4), slow trap t2 = 17 (prob 1/4)
    p1, p2 = Fraction(3, 4), Fraction(1, 4)
    t1, t2 = Fraction(1), Fraction(17)
    m1 = p1 * t1 + p2 * t2         # = 5
    m2 = p1 * t1**2 + p2 * t2**2   # = 3/4 + 289/4 = 73
    var = m2 - m1**2               # = 48
    cv2 = var / (m1**2)            # = 48/25 > 1!
    assert m1 == 5 and m2 == 73 and var == 48 and cv2 == Fraction(48, 25) > 1
    assert m2 > 2 * m1**2
    checks.append(f"dna_search_broad_cv2={cv2}>1,m1={m1},m2={m2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DNA_SEARCH_RESETTING_CV2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
