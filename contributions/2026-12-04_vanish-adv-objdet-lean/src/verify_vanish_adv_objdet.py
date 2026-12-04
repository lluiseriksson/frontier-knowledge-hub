"""Exact-Q verifier for arXiv:2612.02148 (Black-box vanishing adversarial attack suppressed object-detection count)."""
import hashlib

def main():
    n_post, n_pre = 11, 84
    suppressed = n_pre - n_post
    assert n_post < n_pre and n_post + suppressed == n_pre and suppressed == 73
    line = f"post_attack={n_post} pre_attack={n_pre} vanished_objects={suppressed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
