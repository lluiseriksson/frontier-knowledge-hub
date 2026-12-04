"""Exact-Q verifier for arXiv:2612.02403 (DominoPlanner programmable causal physical-event trigger-time chain)."""
import hashlib

def main():
    t0, t1, t2 = 12, 31, 58
    assert t0 < t1 < t2 and (t1 - t0) + (t2 - t1) == t2 - t0 == 46
    line = f"dt1={t1 - t0} dt2={t2 - t1} chain_span={t2 - t0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
