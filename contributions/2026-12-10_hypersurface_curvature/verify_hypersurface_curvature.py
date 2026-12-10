"""Exact zero-float verifier for arXiv:2612.09168 (Hypersurface Curvature)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mean_curvatures(kappas: list[Fraction]) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    n = len(kappas)
    h1 = sum(kappas, Fraction(0)) / n
    s2 = Fraction(0)
    for i in range(n):
        for j in range(i + 1, n):
            s2 += kappas[i] * kappas[j]
    h2 = s2 / (n * (n - 1) // 2)
    norm_a2 = sum(k * k for k in kappas)
    scalar_r = Fraction(2) * s2 / (n * (n - 1))
    return h1, h2, norm_a2, scalar_r


def newton_maclaurin_gap(kappas: list[Fraction]) -> Fraction:
    n = len(kappas)
    h1, h2, norm_a2, _ = mean_curvatures(kappas)
    assert n * n * h1 * h1 - norm_a2 == n * (n - 1) * h2
    return h1 * h1 - h2


def main() -> None:
    checks_passed = 0

    sample_specs = [
        [Fraction(2), Fraction(3), Fraction(5), Fraction(7)],
        [Fraction(-1, 2), Fraction(3, 4), Fraction(5, 4), Fraction(7, 2), Fraction(1)],
        [Fraction(3, 5), Fraction(3, 5), Fraction(3, 5)],
    ]
    max_umbilic_gap = Fraction(0)
    for kappas in sample_specs:
        n = len(kappas)
        h1, h2, norm_a2, scalar_r = mean_curvatures(kappas)
        assert scalar_r == h2
        assert n * (n - 1) * scalar_r == n * n * h1 * h1 - norm_a2
        gap = newton_maclaurin_gap(kappas)
        assert gap >= 0
        assert (norm_a2 - n * h1 * h1) == Fraction(n * (n - 1)) * gap
        if gap > max_umbilic_gap:
            max_umbilic_gap = gap
    assert max_umbilic_gap > 0
    checks_passed += 1

    kappas_4 = [Fraction(2), Fraction(3), Fraction(4), Fraction(7)]
    n = 4
    h1, h2, norm_a2, scalar_r = mean_curvatures(kappas_4)
    assert scalar_r >= 0 and norm_a2 <= n * n * h1 * h1
    umbilic = [Fraction(4), Fraction(4), Fraction(4), Fraction(4)]
    uh1, uh2, unorm, uscal = mean_curvatures(umbilic)
    assert unorm == n * uh1 * uh1
    assert uh1 * uh1 == uh2
    assert (n - 1) * (n - 1) * uscal - n * (n - 2) * uh1 * uh1 == uh1 * uh1
    checks_passed += 1

    c = Fraction(5, 3)
    scaled = [c * k for k in kappas_4]
    sh1, sh2, snorm, sscal = mean_curvatures(scaled)
    assert sh1 == c * h1
    assert sh2 == c * c * h2
    assert snorm == c * c * norm_a2
    assert sscal == c * c * scalar_r
    assert newton_maclaurin_gap(scaled) == c * c * newton_maclaurin_gap(kappas_4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09168",
        "checks": checks_passed,
        "max_umbilic_gap": str(max_umbilic_gap),
        "sample_norm_a2": str(norm_a2),
        "sample_h2": str(h2),
        "scaled_h2": str(sh2),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
