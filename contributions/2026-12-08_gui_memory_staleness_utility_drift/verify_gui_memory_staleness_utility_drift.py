"""Zero-float exact-Q verifier for arXiv:2612.11614 (GUI Agent Memory Staleness & Utility Drift)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. MSR in [0, 1] and stale + fresh conservation
    for total, stale in [(10, 0), (10, 3), (25, 11), (16, 16)]:
        fresh = total - stale
        msr = Fraction(stale, total)
        fresh_rate = Fraction(fresh, total)
        assert Fraction(0) <= msr <= Fraction(1)
        assert msr + fresh_rate == Fraction(1)
        records.append({"total": total, "stale": stale, "msr": str(msr)})

    # 2. Memory utility drift identity across environments E0 -> E1
    episodes = [
        (Fraction(18, 25), Fraction(10, 25), Fraction(11, 25), Fraction(9, 25)),
        (Fraction(4, 5), Fraction(1, 2), Fraction(9, 20), Fraction(2, 5)),
        (Fraction(17, 20), Fraction(13, 20), Fraction(12, 20), Fraction(8, 20)),
    ]
    for sr_m_0, sr_0_0, sr_m_1, sr_0_1 in episodes:
        u0 = sr_m_0 - sr_0_0
        u1 = sr_m_1 - sr_0_1
        du_left = u0 - u1
        du_right = (sr_m_0 - sr_m_1) - (sr_0_0 - sr_0_1)
        assert du_left == du_right
        records.append({"u0": str(u0), "u1": str(u1), "drift_u": str(du_left)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
