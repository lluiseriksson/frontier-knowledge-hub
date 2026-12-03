"""Exact-Q audit for arXiv:2612.01896 (Richard Laszlo Nagy, Kyle Keefer Allison, Gergo Hamar, Andras Laszlo, Alysia Diane Marino, Yoshikazu Nagai):
High two-track resolution TPC concept: the Long-Target Tracker of the NA61/SHINE experiment at CERN:
exact integer verification of linear TPC electron drift x = v_d * t:
two ionizing tracks arriving at times t1 < t2 with positive drift velocity v_d > 0 separate spatially
by EXACT distance v_d * t2 - v_d * t1 == v_d * (t2 - t1) > 0!"""
import hashlib

def main():
    checks = []
    vd = 50  # um / ns
    for t1, t2 in ((10, 25), (100, 108), (0, 20)):
        assert vd * t2 - vd * t1 == vd * (t2 - t1)
        assert vd * t1 < vd * t2
    checks.append("tpc_two_track:linear_drift_sep=3/3")
    payload = "|".join(checks)
    print("TPC_TWO_TRACK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
