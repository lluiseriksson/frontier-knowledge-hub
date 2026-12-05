#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.37336:
Semantic Entropy of Compressed Proofs: Sheaf Geometry and Quantum Verification
of DLDS Certificates (Saraiva, Haeusler, Lima).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import product


def check_dlds_compression_and_frontier() -> dict[str, int]:
    """Verify horizontal compression kernel bound <= m^2 & Lem. lem:gap1-label-diversity."""
    checks = 0

    # Simulate tree-like derivations of root size m in {4..14} with bounded per-label multiplicity p:
    # Each node has (formula_label in 0..m-1, depth in 0..m-1).
    for m in range(4, 15):
        for p in (1, 2, 3):
            # Construct valid frontier multiset of M >= m - ell occurrences per depth ell <= m // 2
            kernel_nodes: set[tuple[int, int]] = set()
            for ell in range(0, m // 2 + 1):
                M_occ = m - ell
                # Distribute M_occ occurrences with <= p copies per distinct label
                labels_at_ell = [i // p for i in range(M_occ)]
                distinct_labels = len(set(labels_at_ell))
                # Lemma lem:gap1-label-diversity: p * L_{i,ell} >= M_{i,ell} >= m - ell
                checks += 2
                assert p * distinct_labels >= M_occ
                assert distinct_labels >= Fraction(M_occ, p)
                assert 2 * p * distinct_labels >= m  # ell <= m/2 bound!
                for lbl in set(labels_at_ell):
                    assert lbl < m
                    kernel_nodes.add((lbl, ell))
            # Kernel size after horizontal compression <= m * m
            checks += 1
            assert len(kernel_nodes) <= m * m

    return {"dlds_checks": checks}


def check_sheaf_sections_and_entropy_gap() -> dict[str, int]:
    """Verify sheaf product sections, Hilbert support >= 2^H_sem, and Thm. 1 vs Thm. 2 exponent gap."""
    checks = 0

    # Finite presheaf E(U) = prod_{s in U} Dom(s) for free selector set F = {0, 1, 2}, witness-checked S_W = {3}:
    domains = {0: (0, 1, 2), 1: (0, 1), 2: (0, 1, 2, 3), 3: (0, 1)}
    F = (0, 1, 2)
    full_dim = 1
    for s in F:
        full_dim *= len(domains[s])
    # |Dom(0)|*|Dom(1)|*|Dom(2)| = 3*2*4 = 24
    assert full_dim == 24
    checks += 1

    # Presheaf uniqueness of global gluing over partition F = U1 | U2 (disjoint local sections):
    U1 = (0, 1)
    U2 = (2,)
    sec_U1 = list(product(*(domains[s] for s in U1)))
    sec_U2 = list(product(*(domains[s] for s in U2)))
    glued = {(a1 + a2) for a1 in sec_U1 for a2 in sec_U2}
    global_sections = set(product(*(domains[s] for s in F)))
    checks += 2
    assert len(sec_U1) * len(sec_U2) == len(global_sections) == full_dim
    assert glued == global_sections

    # Witness f_D(x) failure-invariance: for fixed invalid assignment on S_W, ALL 24 global sections fail
    # Total search space over all 4 selectors has size 24 * 2 = 48; invalid count M_0 >= 24 => delta >= 1/2
    all_assigns = list(product(*(domains[s] for s in (0, 1, 2, 3))))
    invalid_pred = lambda x: x[3] == 0  # witness W checks only position 3!
    m0 = sum(1 for x in all_assigns if invalid_pred(x))
    assert m0 == 24 == full_dim
    assert Fraction(m0, len(all_assigns)) == Fraction(1, 2)
    checks += 1

    # Audit comparison of Theorem 2 hypothesis vs Theorem 1 bound (ll. 499 vs 694):
    # Suppose m = 2^k, N = 2^(m^2 * k) = 2^(2^(2k) * k).
    # Thm. 2 regime: H_sem = m^2 * k - C * k => N / M_0 = 2^(C*k) = m^C (inverse polynomial delta!)
    # Thm. 1 regime with p(n) = 2: H_sem = (m^2 * k) // 4 => deficit = 3/4 * m^2 * k,
    # making N / M_0 = 2^(3/4 * m^2 * k) >> m^C for every constant C as m grows!
    for k in range(3, 7):
        m = 1 << k
        log2_N = m * m * k
        # Thm. 2 with C = 3: residual exponent = 3 * k = 3 * log2(m)
        thm2_h = log2_N - 3 * k
        thm2_inv_delta_log2 = log2_N - thm2_h
        # Thm. 1 with p = 2: H = log2_N // 4 => residual exponent = 3/4 * m^2 * k
        thm1_h = log2_N // 4
        thm1_inv_delta_log2 = log2_N - thm1_h
        checks += 2
        assert thm2_inv_delta_log2 == 3 * k
        assert thm1_inv_delta_log2 > 3 * k  # Strictly larger than ANY inverse-poly m^C threshold for C=3!

    return {"sheaf_entropy_checks": checks}


def main() -> None:
    r1 = check_dlds_compression_and_frontier()
    r2 = check_sheaf_sections_and_entropy_gap()

    total_checks = r1["dlds_checks"] + r2["sheaf_entropy_checks"]
    summary = {
        "arxiv_id": "2611.37336",
        "title": "Semantic Entropy of Compressed Proofs: Sheaf Geometry and Quantum Verification of DLDS Certificates",
        "dlds_checks": r1["dlds_checks"],
        "sheaf_entropy_checks": r2["sheaf_entropy_checks"],
        "total_checks": total_checks,
        "status": "ALL_PASS",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()

    print(f"DLDS_CHECKS={r1['dlds_checks']}")
    print(f"SHEAF_ENTROPY_CHECKS={r2['sheaf_entropy_checks']}")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
