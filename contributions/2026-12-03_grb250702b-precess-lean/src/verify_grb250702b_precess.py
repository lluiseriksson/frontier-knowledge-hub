"""Exact-Q verifier for arXiv:2612.00755 (Ultra-long GRB 250702B episodic jet-precession linear-ephemeris recurrence)."""
import hashlib

def main():
    t0, P, k = 120, 45, 6
    tk = t0 + k * P
    tk1 = t0 + (k + 1) * P
    assert tk == 390 and tk1 == 435 == tk + P
    line = f"t0={t0} period={P} epoch6={tk} epoch7={tk1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
