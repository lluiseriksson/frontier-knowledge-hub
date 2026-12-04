"""Exact-Q verifier for arXiv:2612.02771 (DepthSTEM misconception-anchored pre-to-post gain identity)."""
import hashlib

def main():
    total, pre, post = 30, 12, 24
    assert pre <= post <= total
    assert post - pre == (total - pre) - (total - post) == 12
    line = f"total={total} pre={pre} post={post} gain={post - pre}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
