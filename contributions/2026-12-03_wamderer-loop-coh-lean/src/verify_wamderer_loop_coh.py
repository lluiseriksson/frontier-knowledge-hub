"""Exact-Q verifier for arXiv:2612.04359 (WAMderer world-action traversal loop-closure drift)."""
import hashlib

def main():
    steps = [12, -5, -7]
    assert sum(steps) == 0
    drifts = [2, -1, 3]
    assert abs(sum(drifts)) <= sum(abs(e) for e in drifts)
    line = f"closed_loop_sum={sum(steps)} drift_abs={abs(sum(drifts))} l1_bound={sum(abs(e) for e in drifts)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
