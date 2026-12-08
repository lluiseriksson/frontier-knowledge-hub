"""Zero-float exact-Q verifier for arXiv:2612.11425 (Code2LiveDeck Weight Conservation)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Exact uniform horizon/element weight sum sum_k sum_u w_ku^H == 1
    for N_H, sizes in [(3, [4, 2, 5]), (4, [1, 3, 2, 6])]:
        assert len(sizes) == N_H
        tot = sum(sizes[k] * Fraction(1, N_H * sizes[k]) for k in range(N_H))
        assert tot == Fraction(1)
        records.append({"N_H": N_H, "sizes": sizes, "total_wH": str(tot)})

    # 2. Stratified group weights over lengths L_kj (using exact square roots via square sizes L_kj = r^2):
    # w_kj = (3/4) * sqrt(L_kj) / sum_i sqrt(L_ki) * (1 / L_kj) per element -> sums to 3/4!
    for roots in ([2, 3, 5], [1, 2, 2, 3]):
        L_list = [r * r for r in roots]
        sum_r = sum(roots)
        w_per_group = [Fraction(3, 4) * Fraction(r, sum_r) * Fraction(1, L) for r, L in zip(roots, L_list)]
        total_E = sum(L * wg for L, wg in zip(L_list, w_per_group))
        assert total_E == Fraction(3, 4)
        # Combined with 1/4 block on C_k gives exact 1 partition
        assert total_E + Fraction(1, 4) == Fraction(1)
        records.append({"roots": roots, "E_weight_sum": str(total_E)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
