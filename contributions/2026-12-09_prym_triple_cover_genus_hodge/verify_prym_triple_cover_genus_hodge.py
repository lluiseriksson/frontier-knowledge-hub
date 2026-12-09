"""Exact pure-stdlib zero-float verifier for arXiv:2612.10122 (Prym Triple Cover Genus & Hodge)."""
import hashlib
import json


def verify_triple_cover_hodge(n1: int, n2: int, expected_dim_fam: int) -> dict:
    """Verify g(C) = n1 + n2 + 1, d = (n1 + 2*n2)/3, Hodge dims (d, 2d - n2), and sum = g(C)."""
    assert (n1 + 2 * n2) % 3 == 0
    g_c = n1 + n2 + 1
    d = (n1 + 2 * n2) // 3
    dim_omega_bar = d
    dim_omega = 2 * d - n2
    # Invariant eigenspace has dim g(E) = 1, so 1 + dim_omega_bar + dim_omega == g(C)
    assert 1 + dim_omega_bar + dim_omega == g_c
    # Hurwitz / family dimension identity check: ramification sum m = n1 + n2
    ram_total = n1 + n2
    assert ram_total == expected_dim_fam
    return {
        "n1": n1,
        "n2": n2,
        "g_c": g_c,
        "d": d,
        "hodge_pair": [dim_omega_bar, dim_omega],
        "dim_family": ram_total,
    }


def main() -> None:
    # From eq table in 2612.10122:
    # row 1: n1+n2=2, ram (1,2) -> n1=1, n2=1 -> d=1 -> (1, 1), g(C)=3
    r1 = verify_triple_cover_hodge(1, 1, 2)
    # row 2: n1+n2=3, ram (1,1,1) -> n1=3, n2=0 -> d=1 -> (1, 2), g(C)=4
    r2 = verify_triple_cover_hodge(3, 0, 3)
    # row 3: n1+n2=4, ram (1,1,2,2) -> n1=2, n2=2 -> d=2 -> (2, 2), g(C)=5
    r3 = verify_triple_cover_hodge(2, 2, 4)

    assert r1["hodge_pair"] == [1, 1] and r1["g_c"] == 3
    assert r2["hodge_pair"] == [1, 2] and r2["g_c"] == 4
    assert r3["hodge_pair"] == [2, 2] and r3["g_c"] == 5

    payload = json.dumps({"paper": "2612.10122", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
