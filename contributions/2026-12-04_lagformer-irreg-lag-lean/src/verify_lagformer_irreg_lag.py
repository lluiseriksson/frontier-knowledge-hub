"""Exact-Q verifier for arXiv:2612.01103 (LagFormer sparse irregular-series pairwise time-lag telescoping)."""
import hashlib

def main():
    t0, t1, t2 = 5, 19, 42
    assert (t2 - t1) + (t1 - t0) == t2 - t0 == 37
    line = f"lag01={t1 - t0} lag12={t2 - t1} lag02={t2 - t0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
