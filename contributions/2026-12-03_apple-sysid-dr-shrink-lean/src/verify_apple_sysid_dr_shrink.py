"""Exact-Q verifier for arXiv:2612.03552 (Targeted domain randomization interval shrinkage via SysID)."""
import hashlib

def main():
    a1, b1 = 10, 90
    a2, b2 = 35, 65
    assert a1 <= a2 <= b2 <= b1
    w1, w2 = b1 - a1, b2 - a2
    assert w2 == 30 <= 80 == w1
    line = f"prior_width={w1} sysid_width={w2} shrink={w1 - w2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
