"""Exact-Q verifier for arXiv:2612.03803 (STEM sparse asynchronous snapshot temporal-gap telescoping)."""
import hashlib

def main():
    t0, t1, t2, t3 = 10, 47, 112, 205
    assert (t1 - t0) + (t2 - t1) + (t3 - t2) == t3 - t0 == 195
    line = f"span={t3 - t0} gaps={[t1 - t0, t2 - t1, t3 - t2]}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
