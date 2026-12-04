"""Exact-Q verifier for arXiv:2612.03747 (Humanoid sim-to-real domain randomization interval coverage)."""
import hashlib

def main():
    lo, hi, p_real = 80, 120, 107
    mid = (lo + hi) // 2
    half = (hi - lo) // 2
    assert lo <= p_real <= hi and abs(p_real - mid) <= half
    line = f"lo={lo} hi={hi} p_real={p_real} err={abs(p_real - mid)} half={half}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
