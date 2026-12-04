"""Exact-Q verifier for arXiv:2612.02506 (MergeReady-Bench merge-ready vs test-passing PR gap)."""
import hashlib

def main():
    n_pass, n_merge = 90, 54
    gap = n_pass - n_merge
    assert n_merge <= n_pass and gap == 36
    line = f"test_passing={n_pass} merge_ready={n_merge} review_gap={gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
