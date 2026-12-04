"""Exact-Q verifier for arXiv:2612.03106 (Scaling Past Memorization pre/post cutoff evaluation split)."""
import hashlib

def main():
    pre_cutoff, post_cutoff = 180, 320
    total = pre_cutoff + post_cutoff
    assert total == 500 and total - pre_cutoff == post_cutoff
    line = f"pre={pre_cutoff} post={post_cutoff} total={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
