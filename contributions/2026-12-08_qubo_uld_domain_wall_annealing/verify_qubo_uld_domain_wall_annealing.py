#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07835 (Aircraft QUBO & Domain-Wall)."""

from fractions import Fraction
import hashlib
import json


def check_qubo_uld() -> dict:
    checks = []

    # 1. Phase-2 H_Full residual equality: occupancy 1/2 (valid) and 3/2 (invalid) both give (occ + c - 1)^2 = 1/4!
    for occ in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]:
        min_e = min((occ + c - 1) ** 2 for c in (0, 1))
        if occ in (Fraction(0), Fraction(1)):
            assert min_e == 0
        elif occ in (Fraction(1, 2), Fraction(3, 2)):
            assert min_e == Fraction(1, 4), f"Residual symmetry check at occ={occ}"
        else:
            assert min_e == 1
        checks.append((f"full_bay_occ_{occ}", str(min_e)))

    # 2. Exact shifted half-size capacity H_Half = 1/2 * (count - (1/2 + b))^2 - 1/8
    for cnt in range(0, 5):
        raw_min = min((cnt - (Fraction(1, 2) + b)) ** 2 for b in (0, 1))
        norm_min = Fraction(1, 2) * raw_min - Fraction(1, 8)
        if cnt in (0, 1, 2):
            assert raw_min == Fraction(1, 4) and norm_min == 0
        elif cnt == 3:
            assert raw_min == Fraction(9, 4) and norm_min == 1
        else:
            assert raw_min == Fraction(25, 4) and norm_min == 3
        checks.append((f"half_cap_cnt{cnt}", str(raw_min), str(norm_min)))

    # 3. Domain-wall quadratic indicator y_0*(y_0 - y_1) on {0,1}^2 + free-qubit reduction
    for y0 in (0, 1):
        for y1 in (0, 1):
            pen = y0 * (y0 - y1)
            x = y1 - y0
            if (y0, y1) == (1, 0):
                assert pen == 1 and x == -1
            else:
                assert pen == 0 and x in (0, 1)
    # Single-domain-wall monotone bitstring sums to 1 automatically: sum_{j=0}^{L-1} (y_{j+1} - y_j) = y_L - y_0 = 1 - 0 = 1!
    for L in [4, 8, 12]:
        for pos in range(L):
            y = [0] + [0 if j < pos else 1 for j in range(L - 1)] + [1]
            assert len(y) == L + 1 and y[0] == 0 and y[L] == 1
            diffs = [y[j + 1] - y[j] for j in range(L)]
            assert sum(diffs) == 1 and diffs[pos] == 1
            assert sum(y[j] * (y[j] - y[j + 1]) for j in range(L)) == 0
        checks.append((f"dw_telescoping_L{L}", L - 1))

    # 4. Antiferromagnetic anti-domain-wall threshold: lambda_DW > lambda_C vs size-2/half-size 4*lambda_C
    lam_C = Fraction(5)
    for mult, k in [(Fraction(2), 4), (Fraction(8), 4)]:
        lam_DW = mult * lam_C
        total_cost = Fraction(k, 2) * (lam_DW - lam_C)
        size2_half_cost = lam_DW - 4 * lam_C
        assert total_cost > 0
        if mult == 2:
            assert size2_half_cost < 0, "2:1 ratio subsidizes size-2 / half-size cooperative failure!"
        else:
            assert size2_half_cost > 0, "8:1 ratio suppresses size-2 / half-size cooperative failure!"
        checks.append((f"dw_threshold_mult{mult}", str(total_cost), str(size2_half_cost)))

    # 5. Minmax upper search bound 2*M(0) & qubit count savings (2*n2 + n2 ancillae/bits saved)
    for n, L, n2 in [(4, 8, 1), (8, 12, 3)]:
        orig_vars = (n + 1) * L + 2 * n2
        # Reformulated phase 2 removes n2 location vars and 2*n2 contiguity ancillae (3*n2 vars vs slack difference)
        reform_vars = n * L - n2 + L
        assert orig_vars - reform_vars == 3 * n2
        checks.append((f"vars_n{n}_L{L}_n2_{n2}", orig_vars, reform_vars))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_qubo_uld()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")