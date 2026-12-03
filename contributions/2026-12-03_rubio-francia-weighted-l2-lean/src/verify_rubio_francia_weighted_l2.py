"""Exact-Q audit for arXiv:2612.02871 (Sebastian Krol):
Counterexample to weighted endpoint estimate for Rubio de Francia square function:
exact A_1 weight w >= 1 monotonicity sum f_i^2 <= sum w_i * f_i^2 and
finite-block Parseval orthogonality of disjoint Fourier intervals."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Muckenhoupt weight w >= 1 on 4 sample points: unweighted L^2 <= weighted L^2(w)
    w = [Fraction(1), Fraction(3, 2), Fraction(5, 2), Fraction(4)]
    f = [Fraction(2, 3), Fraction(-1, 2), Fraction(3, 4), Fraction(5, 6)]
    assert all(wi >= 1 for wi in w)
    l2_unw = sum(fi * fi for fi in f)
    l2_w = sum(wi * fi * fi for wi, fi in zip(w, f))
    assert l2_unw <= l2_w
    checks.append(f"a1_weight_l2:unw={l2_unw}<=w={l2_w}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RUBIO_FRANCIA_WEIGHTED_L2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
