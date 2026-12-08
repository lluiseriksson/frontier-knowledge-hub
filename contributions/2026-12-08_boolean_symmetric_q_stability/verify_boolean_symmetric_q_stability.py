"""Exact zero-float verifier for arXiv:2612.11578 (Symmetric q-Stability of Boolean Functions)."""

from fractions import Fraction
import hashlib
import json


def apply_trho(g_table: list[Fraction], n: int, d: Fraction) -> list[Fraction]:
    size = 1 << n
    out = []
    for x in range(size):
        acc = Fraction(0)
        for y in range(size):
            hd = (x ^ y).bit_count()
            w = ((Fraction(1) - d) ** (n - hd)) * (d ** hd)
            acc += w * g_table[y]
        out.append(acc)
    return out


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # Balanced Boolean functions g : {-1,1}^3 -> {0,1} (exact E[g] = 1/2):
    # Dictator, Parity, 3-Majority, Bent/Tribes-like balanced map
    n = 3
    size = 1 << n
    g_dict = [Fraction((y >> 0) & 1) for y in range(size)]
    g_par = [Fraction(y.bit_count() & 1) for y in range(size)]
    g_maj = [Fraction(1 if y.bit_count() >= 2 else 0) for y in range(size)]
    # Symmetric anti-complement balanced function
    g_mix = [Fraction(1 if y in (0, 3, 5, 6) else 0) for y in range(size)]
    funcs = [("dictator", g_dict), ("parity", g_par), ("majority", g_maj), ("mixed", g_mix)]

    for _, g in funcs:
        assert sum(g, Fraction(0)) / size == Fraction(1, 2)

    for rho in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        d = (Fraction(1) - rho) / 2
        assert Fraction(0) <= d <= Fraction(1, 2)
        ext9 = d ** 9 + (Fraction(1) - d) ** 9
        # Row sum conservation ((1-d) + d)^n = 1
        row_sum = sum(
            Fraction(1) * ((Fraction(1) - d) ** (n - y.bit_count())) * (d ** y.bit_count())
            for y in range(size)
        )
        assert row_sum == Fraction(1)
        checks += 1

        for name, g in funcs:
            tg = apply_trho(g, n, d)
            assert sum(tg, Fraction(0)) / size == Fraction(1, 2)
            # Symmetric q=9 functional S_{9,sym}(g) <= d^9 + (1-d)^9
            s9 = sum(v ** 9 + (Fraction(1) - v) ** 9 for v in tg) / size
            if name == "dictator":
                assert s9 == ext9
            else:
                assert s9 <= ext9
            # Flip symmetry S_q(1-g) == S_q(g)
            tg_comp = apply_trho([Fraction(1) - u for u in g], n, d)
            s9_comp = sum(v ** 9 + (Fraction(1) - v) ** 9 for v in tg_comp) / size
            assert s9_comp == s9
            # Convex q=2 variance relation: E[v^2 + (1-v)^2] = 1 - 2 E[v(1-v)]
            s2 = sum(v * v + (Fraction(1) - v) * (Fraction(1) - v) for v in tg) / size
            assert s2 <= d ** 2 + (Fraction(1) - d) ** 2
            checks += 1
    transcript.append("sym_q9_stability:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
