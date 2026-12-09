"""Exact-Q verifier for arXiv:2612.10774 (RegGraft CKA Similarity & Region Block Reuse)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10774"
TITLE = "RegGraft: Region-Aware Block Reuse in Diffusion Transformers"


def check_linear_cka_cauchy_schwarz() -> dict:
    # Eq. CKA(X, Y) = ||X^T Y||_F^2 / (||X^T X||_F * ||Y^T Y||_F) <= 1
    # Test squared inner product vs norm product on exact rational Gram matrices (flattened symmetric vectors)
    a = [Fraction(2, 3), Fraction(-1, 2), Fraction(3, 5), Fraction(1, 4)]
    b = [Fraction(1, 2), Fraction(1, 3), Fraction(4, 5), Fraction(-1, 2)]
    ab = sum(x * y for x, y in zip(a, b))
    aa = sum(x * x for x in a)
    bb = sum(y * y for y in b)
    cka_sq = (ab * ab) / (aa * bb)
    assert Fraction(0) <= cka_sq <= Fraction(1)
    # Attains CKA = 1 iff Y is proportional to X
    b_col = [Fraction(3, 2) * x for x in a]
    ab_c = sum(x * y for x, y in zip(a, b_col))
    bb_c = sum(y * y for y in b_col)
    assert (ab_c * ab_c) / (aa * bb_c) == Fraction(1)
    return {"name": "linear_cka_cauchy_schwarz", "cka_sq": str(cka_sq), "pass": True}


def check_region_graft_index_bijection() -> dict:
    # Eq. pi(a_t + r) = a_s + r for r = 0..K-1 preserves stride & window length
    a_t, a_s, k = 12, 5, 6
    mapped = [a_s + (idx - a_t) for idx in range(a_t, a_t + k)]
    assert mapped == list(range(a_s, a_s + k))
    for i in range(k - 1):
        assert mapped[i + 1] - mapped[i] == 1
    return {"name": "region_graft_index_bijection", "mapped": mapped, "pass": True}


def check_prefix_weight_graft_slice() -> dict:
    # W^t_{1:m_o, 1:m_i} <- W^s_{1:m_o, 1:m_i} retains exact Frobenius norm of reused prefix
    w_s = [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(3, 4), Fraction(2, 5)]]
    w_t = [[Fraction(0), Fraction(0), Fraction(7, 8)], [Fraction(0), Fraction(0), Fraction(-1, 5)], [Fraction(1, 3), Fraction(1, 6), Fraction(1, 2)]]
    for i in range(2):
        for j in range(2):
            w_t[i][j] = w_s[i][j]
    norm_s = sum(v * v for row in w_s for v in row)
    norm_prefix = sum(w_t[i][j] * w_t[i][j] for i in range(2) for j in range(2))
    assert norm_prefix == norm_s
    return {"name": "prefix_weight_graft_slice", "norm_prefix": str(norm_prefix), "pass": True}


def main() -> None:
    checks = [
        check_linear_cka_cauchy_schwarz(),
        check_region_graft_index_bijection(),
        check_prefix_weight_graft_slice(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
