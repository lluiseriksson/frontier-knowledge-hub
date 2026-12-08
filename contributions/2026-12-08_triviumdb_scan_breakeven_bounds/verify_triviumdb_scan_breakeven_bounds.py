"""Zero-float exact-Q verifier for arXiv:2612.11517 (TriviumDB Execution Cost Bounds)."""
from fractions import Fraction
import hashlib
import json

def t_pf(s, N, c_idx_per_item, c_pld, c_vec):
    return s * N * (c_idx_per_item + c_pld + c_vec)

def t_af(s, B, c_nav, c_pld, c_vec):
    return c_nav + B * c_pld + min(B, s * B) * c_vec

def main():
    records = []
    N = 10000
    c_idx = Fraction(1, 5)
    c_pld = Fraction(3, 2)
    c_vec = Fraction(4, 1)
    c_nav = Fraction(50, 1)
    B = Fraction(100, 1)

    for s_num in range(0, 11):
        s = Fraction(s_num, 10)
        assert min(B, s * B) == s * B
        pf = t_pf(s, N, c_idx, c_pld, c_vec)
        af = t_af(s, B, c_nav, c_pld, c_vec)
        records.append({
            "s": str(s),
            "pf": str(pf),
            "af": str(af),
            "pf_beats_af": pf <= af,
        })

    # Verify monotonicity wrt selectivity s
    pfs = [Fraction(r["pf"]) for r in records]
    afs = [Fraction(r["af"]) for r in records]
    assert all(pfs[i] <= pfs[i + 1] for i in range(len(pfs) - 1))
    assert all(afs[i] <= afs[i + 1] for i in range(len(afs) - 1))
    # Verify s > 1 clamping min(B, sB) == B
    assert t_af(Fraction(3, 2), B, c_nav, c_pld, c_vec) == t_af(Fraction(1), B, c_nav, c_pld, c_vec)
    records.append({"clamp_check": "PASS"})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
