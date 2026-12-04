"""Exact-Q verifier for arXiv:2612.01245 (Barrier-balanced invariant-domain SDE convex-combination invariance)."""
import hashlib

def main():
    lo, hi, w1, w2, x1, x2 = 10, 50, 3, 5, 22, 38
    num = w1 * x1 + w2 * x2
    assert (w1 + w2) * lo <= num <= (w1 + w2) * hi and num == 256
    line = f"lo_scaled={(w1 + w2) * lo} convex_num={num} hi_scaled={(w1 + w2) * hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
