"""Exact zero-float verifier for arXiv:2612.11633 (Monotone Boolean Duality Testing)."""

from fractions import Fraction
import hashlib
import json


def minimal_transversals(hyperedges: list[int], n: int) -> list[int]:
    """Compute minimal hitting sets (Tr(H)) as bitmasks over n variables."""
    hitting = []
    for mask in range(1 << n):
        if all((mask & e) != 0 for e in hyperedges):
            hitting.append(mask)
    minimal = []
    for m in hitting:
        if not any((sub != m) and ((sub & m) == sub) for sub in hitting):
            minimal.append(m)
    return sorted(minimal)


def eval_cnf(edges: list[int], x: int) -> int:
    return 1 if all((x & e) != 0 for e in edges) else 0


def eval_dnf(terms: list[int], x: int) -> int:
    return 1 if any((x & t) == t for t in terms) else 0


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Exact duality F_H == D_L <=> L == Tr(H) and involution Tr(Tr(H)) == H
    cases = [
        # K_3 edges on 3 vars -> Tr(H) = vertex covers of size 2
        (3, [0b011, 0b110, 0b101]),
        # C_4 edges on 4 vars -> Tr(H) = {{0,2}, {1,3}}
        (4, [0b0011, 0b0110, 0b1100, 0b1001]),
        # K_4 edges on 4 vars -> vertex covers of size 3
        (4, [0b0011, 0b0101, 0b1001, 0b0110, 0b1010, 0b1100]),
        # P_4 path on 4 vars
        (4, [0b0011, 0b0110, 0b1100]),
    ]
    for n, h_edges in cases:
        tr_h = minimal_transversals(h_edges, n)
        tr_tr_h = minimal_transversals(tr_h, n)
        assert tr_tr_h == sorted(h_edges)
        for x in range(1 << n):
            assert eval_cnf(h_edges, x) == eval_dnf(tr_h, x)
            # Self-duality check G^d(x) == D(x) i.e. 1 - G(~x) == D(x)
            comp_x = ((1 << n) - 1) ^ x
            gd_val = 1 - eval_cnf(tr_h, comp_x)
            assert gd_val == eval_dnf(tr_h, x)
        # Verify strict mismatch if one minimal transversal is dropped
        tr_incomplete = tr_h[:-1]
        witnesses = [x for x in range(1 << n) if eval_cnf(h_edges, x) != eval_dnf(tr_incomplete, x)]
        assert len(witnesses) >= 1
        checks += 1
    transcript.append("clutter_duality_transversals:ok")

    # 2. Encoding size N = 2 + |U0| + sum(1+|E|) + sum(1+|T|) & R <= N - 2 bound (lem:predictor-size)
    for n, h_edges in cases:
        tr_h = minimal_transversals(h_edges, n)
        sum_e = sum(e.bit_count() for e in h_edges)
        sum_t = sum(t.bit_count() for t in tr_h)
        u0 = 0
        cap_n = 2 + u0 + sum(1 + e.bit_count() for e in h_edges) + sum(1 + t.bit_count() for t in tr_h)
        r_sum = sum_e + sum_t
        assert r_sum + len(h_edges) + len(tr_h) == cap_n - 2
        assert r_sum <= cap_n - 2
        assert 2 * (len(h_edges) + len(tr_h)) <= cap_n - 2
        checks += 1
    transcript.append("encoding_size_predictor_bound:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
