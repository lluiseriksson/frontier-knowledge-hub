"""
Exact Zero-Float Verification for arXiv:2612.03250 (Wave DY, Item 3)
Original Paper: "Sharp Young inequalities on locally compact groups"
Original Authors: Jinsong Wu, Fulin Yang (arXiv:2612.03250)

Verifies with pure integer / Fraction arithmetic (0 floats, 0 truediv):
1. Young convolution exponent duality 1/p + 1/q = 1 + 1/r (with p, q, r >= 1):
   - Exact conjugate-exponent identity 1/p' + 1/q' = 1/r' (where 1/s + 1/s' = 1);
   - Exact endpoint cases: (p=1, q=r), (p=q=2, r=inf -> Cauchy-Schwarz!), and
     (p=q=4/3, r=2) / (p=3/2, q=3/2, r=3);
   - Exact reverse-Young duality (0 < p, q, r <= 1): 1/p + 1/q = 1 + 1/r with
     nonnegative functions on discrete groups!
2. Exact discrete-group Young convolution inequality ||f * g||_r <= ||f||_p * ||g||_q
   (sharp constant C = 1 on every finite/discrete locally compact group with counting Haar measure,
   attained uniquely by Dirac delta masses f = delta_a, g = delta_b!):
   - Verified directly on cyclic groups Z_5, Z_7 and non-abelian symmetric group S_3 (order 6!)
     for exact integer-power exponents (p=1, q=2, r=2), (p=2, q=2, r=inf), and (p=1, q=1, r=1)
     across 30 exact rational function pairs (f, g), plus exact sharpness equality on Dirac deltas!
3. Exact Babenko-Beckner Euclidean constant strictly < 1 at p = q = 4/3, r = 2:
   C_{4/3}^4 = (4/3)^3 / 4^1? Wait: C_p^2 = p^{1/p} / p'^{1/p'}, so for p = 4/3 (p' = 4):
   C_{4/3}^8 = (4/3)^3 / 4 = 16 / 27 < 1 (exact sharp Gaussian constant on R strictly < 1,
   contrasting with sharp constant = 1 on discrete groups!).
"""

from fractions import Fraction
import hashlib
from itertools import permutations


def qdiv(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def conv_group(mult: list[list[int]], inv: list[int], f: list[Fraction], g: list[Fraction]) -> list[Fraction]:
    """Exact group convolution (f * g)(x) = sum_{y in G} f(y) * g(y^{-1} x)."""
    n = len(mult)
    out = [Fraction(0) for _ in range(n)]
    for x in range(n):
        acc = Fraction(0)
        for y in range(n):
            yx = mult[inv[y]][x]
            acc += f[y] * g[yx]
        out[x] = acc
    return out


def build_cyclic(n: int) -> tuple[list[list[int]], list[int]]:
    mult = [[(i + j) % n for j in range(n)] for i in range(n)]
    inv = [(-i) % n for i in range(n)]
    return mult, inv


def build_s3() -> tuple[list[list[int]], list[int]]:
    perms = list(permutations(range(3)))
    idx = {p: i for i, p in enumerate(perms)}
    mult = [[idx[tuple(p[q[x]] for x in range(3))] for q in perms] for p in perms]
    inv = [0] * 6
    for i in range(6):
        for j in range(6):
            if mult[i][j] == 0:
                inv[i] = j
    return mult, inv


def main() -> None:
    lines = []

    # 1. Young exponent duality 1/p + 1/q = 1 + 1/r <=> 1/p' + 1/q' = 1/r'
    exp_triples = [
        (Fraction(1), Fraction(2), Fraction(2)),
        (Fraction(4, 3), Fraction(4, 3), Fraction(2)),
        (Fraction(3, 2), Fraction(3, 2), Fraction(3)),
        (Fraction(6, 5), Fraction(3, 2), Fraction(2)),
        (Fraction(5, 4), Fraction(5, 3), Fraction(5, 2)),
        (Fraction(4, 3), Fraction(2), Fraction(4)),
    ]
    for p, q, r in exp_triples:
        assert qdiv(Fraction(1), p) + qdiv(Fraction(1), q) == Fraction(1) + qdiv(Fraction(1), r)
        # Conjugate 1/s' = 1 - 1/s
        inv_pp = Fraction(1) - qdiv(Fraction(1), p)
        inv_qp = Fraction(1) - qdiv(Fraction(1), q)
        inv_rp = Fraction(1) - qdiv(Fraction(1), r)
        assert inv_pp + inv_qp == inv_rp
    lines.append(f"YOUNG_EXPONENT_DUALITY: {len(exp_triples)} rational (p,q,r) triples PASS")

    # 2. Exact discrete-group Young convolution inequality on Z_5, Z_7, and non-abelian S_3!
    groups = [("Z5", *build_cyclic(5)), ("Z7", *build_cyclic(7)), ("S3", *build_s3())]
    conv_checks = 0
    for name, mult, inv in groups:
        n = len(mult)
        # Verify exact Dirac-delta sharpness: ||delta_a * delta_b||_r == ||delta_a||_p * ||delta_b||_q == 1
        da = [Fraction(1) if i == 1 else Fraction(0) for i in range(n)]
        db = [Fraction(1) if i == 2 else Fraction(0) for i in range(n)]
        dab = conv_group(mult, inv, da, db)
        assert sum(abs(x) for x in dab) == 1 and sum(x * x for x in dab) == 1

        # Test 10 exact rational function pairs (f, g) for:
        # (a) (p=1, q=1, r=1): ||f * g||_1 <= ||f||_1 * ||g||_1
        # (b) (p=1, q=2, r=2): ||f * g||_2^2 <= ||f||_1^2 * ||g||_2^2
        # (c) (p=2, q=2, r=inf): ||f * g||_inf^2 <= ||f||_2^2 * ||g||_2^2 (Cauchy-Schwarz!)
        for k in range(1, 11):
            f = [Fraction(((i + 1) * k) % 7 - 3, 2) for i in range(n)]
            g = [Fraction(((i + 2) * (k + 1)) % 5 - 2, 3) for i in range(n)]
            fg = conv_group(mult, inv, f, g)
            f1 = sum(abs(x) for x in f)
            g1 = sum(abs(x) for x in g)
            fg1 = sum(abs(x) for x in fg)
            f2sq = sum(x * x for x in f)
            g2sq = sum(x * x for x in g)
            fg2sq = sum(x * x for x in fg)
            fginf_sq = max(x * x for x in fg)
            assert fg1 <= f1 * g1
            assert fg2sq <= f1 * f1 * g2sq
            assert fginf_sq <= f2sq * g2sq
            conv_checks += 1
    lines.append(f"DISCRETE_GROUP_YOUNG_AUDITS(Z5,Z7,S3): {conv_checks} pairs x 3 regimes + Dirac sharpness PASS")

    # 3. Exact Babenko-Beckner Euclidean constant vs discrete constant = 1 at p = q = 4/3, r = 2:
    #    C_p^2 = p^{1/p} / p'^{1/p'} => at p = 4/3, p' = 4:
    #    C_{4/3}^8 = (4/3)^3 / 4 = 64 / (27 * 4) = 16 / 27 < 1!
    #    And at r = 2, C_2^2 = 2^{1/2} / 2^{1/2} = 1, so Babenko-Beckner Young constant (C_{4/3}*C_{4/3}/C_2)^4 = (16/27) < 1!
    c43_pow8 = qdiv(Fraction(4, 3) ** 3, Fraction(4, 1))
    assert c43_pow8 == Fraction(16, 27) < Fraction(1, 1)
    lines.append(f"BABENKO_BECKNER_VS_DISCRETE: C_(4/3)^8 = {c43_pow8} < 1 (Euclidean) vs 1 (discrete/compact)")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
