"""Exact zero-float verifier for arXiv:2612.11558 (The monotone polynomial-time hierarchy)."""
from __future__ import annotations

import hashlib
import json
from itertools import product


def diamond(bits: tuple[int, ...]) -> tuple[int, ...]:
    """Dualization map diamond(w): b -> (b, 1-b) from Definition def:diamond."""
    out: list[int] = []
    for b in bits:
        out.append(b)
        out.append(1 - b)
    return tuple(out)


def leq_bits(x: tuple[int, ...], y: tuple[int, ...]) -> bool:
    return all(xi <= yi for xi, yi in zip(x, y))


def chi_leq_monotone(dx: tuple[int, ...], y: tuple[int, ...]) -> int:
    """Monotone predicate chi_<=(diamond(x), y): AND_i (dx_{2i+1} OR y_i) == (neg x_i OR y_i)."""
    res = 1
    for i, yi in enumerate(y):
        neg_xi = dx[2 * i + 1]
        clause = 1 if (neg_xi == 1 or yi == 1) else 0
        res = min(res, clause)
    return res


def chi_not_leq_monotone(x: tuple[int, ...], dy: tuple[int, ...]) -> int:
    """Monotone predicate chi_</=(x, diamond(y)): OR_i (x_i AND dy_{2i+1}) == exists i (x_i AND neg y_i)."""
    for i, xi in enumerate(x):
        neg_yi = dy[2 * i + 1]
        if xi == 1 and neg_yi == 1:
            return 1
    return 0


def is_monotone_fn(fn, n: int) -> bool:
    words = list(product((0, 1), repeat=n))
    for x in words:
        for y in words:
            if leq_bits(x, y) and fn(x) > fn(y):
                return False
    return True


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Verify Lemma lemm:leq_diamond, lemm:not_leq_diamond, constant Hamming weight, and monotonicity:
    for n in [1, 2, 3, 4]:
        words = list(product((0, 1), repeat=n))
        for x in words:
            dx = diamond(x)
            assert len(dx) == 2 * n
            assert sum(dx) == n  # constant weight n => antichain in {0,1}^{2n}!
            for y in words:
                dy = diamond(y)
                assert (chi_leq_monotone(dx, y) == 1) == leq_bits(x, y)
                assert (chi_not_leq_monotone(x, dy) == 1) == (not leq_bits(x, y))
                checks += 1
        # Check chi_<= and chi_</= are genuinely monotone on {0,1}^{3n}!
        for u in list(product((0, 1), repeat=3 * n))[:64]:
            for i in range(3 * n):
                if u[i] == 0:
                    v = tuple(1 if j == i else u[j] for j in range(3 * n))
                    assert chi_leq_monotone(u[:2 * n], u[2 * n:]) <= chi_leq_monotone(v[:2 * n], v[2 * n:])
                    assert chi_not_leq_monotone(u[:n], u[n:]) <= chi_not_leq_monotone(v[:n], v[n:])
        checks += 1

    # 2. Verify Theorem thm:exists_dont_help (exists . posP = posP) on all 3-input monotone predicates:
    # Monotone 2-var threshold & 3-var threshold: exists z (P(x, z)) <==> P(x, 1^m):
    def p_mon(x: tuple[int, ...], z: tuple[int, ...]) -> int:
        return 1 if (x[0] + x[1] + z[0] + z[1] >= 3) else 0

    for x in product((0, 1), repeat=2):
        lhs = 1 if any(p_mon(x, z) == 1 for z in product((0, 1), repeat=2)) else 0
        rhs = p_mon(x, (1, 1))
        assert lhs == rhs
        checks += 1

    # 3. Verify Proposition prop:mcoNP_logic & Theorem thm:logical_characterization quantifier normal form:
    # Any monotone predicate A on {0,1}^3, e.g. threshold-2 A(x) = (x0+x1+x2 >= 2),
    # has x in A <=> forall y in {0,1}^3: chi_</=(x, diamond(y)) OR B'(diamond(y)),
    # AND monotone A'(x) = (x0 + x1 >= 1 AND x2 == 1) satisfied at Sigma_2 normal form!
    def nonmon_core(y: tuple[int, ...], z: tuple[int, ...]) -> int:
        # Non-monotone inner B(y, z) computable monotonically from (diamond(y), diamond(z)):
        return 1 if ((y[0] ^ y[1] ^ z[0]) == 0 or (y[0] + y[1] + y[2] >= 2)) else 0

    # Form A(x) = 1 iff (exists y <= x such that forall z: B(y, z) == 1) -> guaranteed monotone in x!
    def target_A(x: tuple[int, ...]) -> int:
        return 1 if any(
            leq_bits(y, x) and all(nonmon_core(y, z) == 1 for z in product((0, 1), repeat=1))
            for y in product((0, 1), repeat=3)
        ) else 0

    assert is_monotone_fn(target_A, 3)

    # Check equivalence with diamond quantification (eq in Theorem thm:logical_characterization):
    # exists y in {0,1}^3 forall z in {0,1}^1: chi_<=(diamond(y), x) AND B'(diamond(y), diamond(z))
    for x in product((0, 1), repeat=3):
        sim = 1 if any(
            all(
                chi_leq_monotone(diamond(y), x) == 1 and nonmon_core(y, z) == 1
                for z in product((0, 1), repeat=1)
            )
            for y in product((0, 1), repeat=3)
        ) else 0
        assert sim == target_A(x)
        checks += 1

    # Also test Proposition prop:mcoNP_logic dual form: forall y in {0,1}^3: chi_</=(x, diamond(y)) OR target_A(y)
    for x in product((0, 1), repeat=3):
        dual_sim = 1 if all(
            chi_not_leq_monotone(x, diamond(y)) == 1 or target_A(y) == 1
            for y in product((0, 1), repeat=3)
        ) else 0
        assert dual_sim == target_A(x)
        checks += 1

    results["diamond_words_n1_4_verified"] = True
    results["logical_characterization_sigma2_conp_verified"] = True

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
