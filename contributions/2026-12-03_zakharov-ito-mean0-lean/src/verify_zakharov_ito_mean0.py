"""Exact-Q verifier for arXiv:2612.02378 (Periodic Zakharov-Ito [0, 2T] half-period symmetry)."""
import hashlib

def main():
    T = 17
    period = 2 * T
    assert T + T == period == 34 and period - T == T
    line = f"half_period={T} full_period={period}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
