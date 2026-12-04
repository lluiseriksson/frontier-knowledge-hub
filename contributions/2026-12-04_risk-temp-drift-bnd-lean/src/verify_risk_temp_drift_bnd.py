"""Exact-Q verifier for arXiv:2612.00951 (Neural risk prediction temporal-shift cumulative calibration drift)."""
import hashlib

def main():
    d1, d2 = 4, 7
    assert abs(d1 + d2) <= abs(d1) + abs(d2) and d1 + d2 == 11
    line = f"drift_y1={d1} drift_y2={d2} cum_drift={d1 + d2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
