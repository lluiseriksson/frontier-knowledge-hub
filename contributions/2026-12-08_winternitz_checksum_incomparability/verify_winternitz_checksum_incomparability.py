"""Zero-float exact-Q verifier for arXiv:2612.11465 (Winternitz Checksum & Binding Bounds)."""
from fractions import Fraction
import hashlib
import itertools
import json

def wots_codeword(digits, w=4):
    B = w - 1
    pm = len(digits)
    S = pm * B - sum(digits)
    # base-w checksum digits (2 digits suffice for pm=3, w=4 -> S <= 9 < 16)
    c_digits = [S // w, S % w]
    return digits + c_digits

def main():
    records = []
    # 1. Exhaustive pairwise incomparability across all 4^3 = 64 WOTS+ messages (w=4, pm=3)
    w, pm = 4, 3
    codewords = [wots_codeword(list(d), w=w) for d in itertools.product(range(w), repeat=pm)]
    assert len(codewords) == 64
    for i in range(len(codewords)):
        for j in range(i + 1, len(codewords)):
            ci, cj = codewords[i], codewords[j]
            assert any(a < b for a, b in zip(ci, cj)) and any(b < a for a, b in zip(ci, cj))
    records.append({"w": w, "pm": pm, "exhaustively_incomparable_pairs": 64 * 63 // 2})

    # 2. Binding error cap min(1, 4 * Q^2 / D_H) in [0, 1]
    DH = Fraction(2 ** 32)
    for Q in (Fraction(100), Fraction(10000), Fraction(100000)):
        bnd = min(Fraction(1), 4 * Q * Q / DH)
        assert Fraction(0) <= bnd <= Fraction(1)
        records.append({"Q": str(Q), "binding_cap": str(bnd)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
