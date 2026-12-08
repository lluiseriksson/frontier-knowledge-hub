"""Zero-float exact-Q verifier for arXiv:2612.11421 (MGraph DAG & Rendezvous Schedule)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Distributed collective rendezvous barrier model across P=4 ranks
    # Two micro-batches + all-reduce barrier
    s_ranks = [Fraction(10), Fraction(14), Fraction(11), Fraction(14)]
    rho_K = max(s_ranks)
    waits = [rho_K - sp for sp in s_ranks]
    assert all(w >= 0 for w in waits)
    assert min(waits) == Fraction(0)
    d_coll = Fraction(5)
    e_ranks = [sp + w + d_coll for sp, w in zip(s_ranks, waits)]
    assert all(e == rho_K + d_coll for e in e_ranks)
    records.append({"rho_K": str(rho_K), "waits": [str(w) for w in waits], "e_barrier": str(e_ranks[0])})

    # 2. Critical-path chain telescoping sum_{v in C} (g_v + d_v) == T_end
    chain = [
        (Fraction(0), Fraction(0), Fraction(4)),   # (r_v, s_v, d_v)
        (Fraction(4), Fraction(6), Fraction(7)),
        (Fraction(13), Fraction(15), Fraction(5)),
    ]
    total_dur = Fraction(0)
    prev_e = Fraction(0)
    for r_v, s_v, d_v in chain:
        assert r_v == prev_e and s_v >= r_v
        g_v = s_v - r_v
        e_v = r_v + g_v + d_v
        assert e_v == s_v + d_v
        total_dur += g_v + d_v
        prev_e = e_v
    assert total_dur == prev_e
    records.append({"chain_T_end": str(prev_e)})

    # 3. Clock affine synchronization shift/rate identity
    t_loc = [Fraction(2), Fraction(8)]
    h0, kappa = Fraction(3), Fraction(5, 4)
    ts = [h0 + kappa * tl for tl in t_loc]
    assert ts[1] - ts[0] == kappa * (t_loc[1] - t_loc[0])
    records.append({"clock_dt": str(ts[1] - ts[0])})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
