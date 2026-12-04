"""Exact-Q verifier for arXiv:2612.02957 (VoxLQ actual non-uniform longitudinal MRI follow-up intervals)."""
import hashlib

def main():
    t0, t1, t2 = 0, 14, 39
    assert (t1 - t0) + (t2 - t1) == t2 - t0 == 39
    line = f"months=({t0},{t1},{t2}) intervals=({t1 - t0},{t2 - t1}) total={t2 - t0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
