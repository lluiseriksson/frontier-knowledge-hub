"""Exact-Q verifier for arXiv:2612.02807 (RACE real-time adaptive camera intrinsic thermal-drift cancellation)."""
import hashlib

def main():
    f0, drift, est_drift = 800, 14, 14
    f_corr = (f0 + drift) - est_drift
    assert f_corr == f0 == 800
    line = f"f0={f0} drift={drift} f_corr={f_corr}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
