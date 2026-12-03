"""Exact-Q audit for arXiv:2612.03676 (Ushangi Goginava):
Subsequence Cesaro means sandwich & incremental recursion, plus convex Orlicz
Young-function midpoint Jensen inequality & superadditivity."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Subsequence Cesaro means of partial sums [2, 5, 11, 22]
    seq = [Fraction(2), Fraction(5), Fraction(11), Fraction(22)]
    c = Fraction(0)
    means = []
    for k, val in enumerate(seq, 1):
        c_new = ((k - 1) * c + val) / k
        assert k * c_new == (k - 1) * c + val
        assert min(seq[:k]) <= c_new <= max(seq[:k])
        c = c_new
        means.append(c)
    assert means == [Fraction(2), Fraction(7, 2), Fraction(6), Fraction(10)]
    checks.append(f"cesaro_means={[str(m) for m in means]}")

    # Convex Orlicz Young function Phi(t) = t^2: midpoint Jensen & superadditivity
    x, y = Fraction(3, 2), Fraction(7, 2)
    assert ((x + y) / 2) ** 2 <= (x**2 + y**2) / 2
    assert (x**2 + y**2) / 2 - ((x + y) / 2) ** 2 == ((x - y) / 2) ** 2 == 1
    assert x**2 + y**2 <= (x + y) ** 2
    checks.append(f"orlicz_jensen_gap=1,superadd:{x**2+y**2}<={(x+y)**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ORLICZ_CESARO_TRANSFER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
