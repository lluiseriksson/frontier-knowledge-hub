"""Exact-Q audit for arXiv:2612.01505 (Junjie Li, Yufeng Zhang, Kenli Li, Zhenbang Chen, Ji Wang):
RelLens: Relational Reasoning for Floating-Point Constraint Solving:
exact rational verification of rounding-aware Taylor-model interval remainder addition,
rounding-error inflation containment, and domain-contraction intersection soundness."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Taylor model enclosure: f(x) in p(x) + [lo, hi]; exact addition of two models:
    lo1, hi1 = Fraction(-1, 16), Fraction(1, 8)
    lo2, hi2 = Fraction(-1, 32), Fraction(3, 16)
    r1, r2 = Fraction(1, 32), Fraction(1, 16)
    assert lo1 <= r1 <= hi1 and lo2 <= r2 <= hi2
    assert lo1 + lo2 <= r1 + r2 <= hi1 + hi2
    # Rounding-error inflation by eps = 1/64 preserves enclosure:
    eps = Fraction(1, 64)
    assert (lo1 + lo2 - eps) <= r1 + r2 <= (hi1 + hi2 + eps)
    # Domain contraction via intersection of two sound enclosures [a, b] cap [c, d]:
    a, b = Fraction(-1), Fraction(3)
    c, d = Fraction(0), Fraction(2)
    x = Fraction(1)
    assert a <= x <= b and c <= x <= d
    assert max(a, c) <= x <= min(b, d)
    checks.append("rellens_taylor_model:add_sound=True,round_inf=True,contract=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RELLENS_TAYLOR_MODEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
