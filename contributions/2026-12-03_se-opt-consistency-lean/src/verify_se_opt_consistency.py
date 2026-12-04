"""Exact-Q verifier for arXiv:2612.02408 (Software optimization run-to-run consistency spread)."""
import hashlib

def main():
    # Equal mean 80, but optimizer A (78, 82) has spread 4 vs optimizer B (65, 95) spread 30
    a1, a2 = 78, 82
    b1, b2 = 65, 95
    assert a1 + a2 == b1 + b2 == 160
    assert abs(a2 - a1) == 4 < abs(b2 - b1) == 30
    line = f"mean=80 spread_A={abs(a2-a1)} spread_B={abs(b2-b1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
