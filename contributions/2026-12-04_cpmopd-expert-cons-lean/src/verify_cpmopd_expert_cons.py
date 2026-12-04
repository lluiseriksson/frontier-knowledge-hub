"""Exact-Q verifier for arXiv:2612.01698 (CP-MOPD multi-expert consensus policy distillation convex bound)."""
import hashlib

def main():
    w1, w2, s1, s2 = 3, 5, 80, 96
    lo = min(s1, s2)
    hi = max(s1, s2)
    num = w1 * s1 + w2 * s2
    assert (w1 + w2) * lo <= num <= (w1 + w2) * hi and num == 720
    line = f"consensus_num={num} lo_bnd={(w1 + w2) * lo} hi_bnd={(w1 + w2) * hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
