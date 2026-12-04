"""Exact-Q verifier for arXiv:2612.01727 (YiGraph multi-stage graph workflow DAG critical path)."""
import hashlib

def main():
    t1, t2, t3 = 15, 40, 25
    seq = t1 + t2 + t3
    par = t1 + max(t2, t3)
    assert par + min(t2, t3) == seq
    assert par == 55 < seq == 80
    line = f"seq={seq} par={par} saved={seq - par}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
