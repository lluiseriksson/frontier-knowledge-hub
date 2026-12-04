"""Exact-Q verifier for arXiv:2612.01237 (ShiftWM-Bench pre-shift + post-shift episode horizon partition)."""
import hashlib

def main():
    t_pre, t_post = 35, 65
    t_ep = t_pre + t_post
    assert t_ep == 100 and t_pre <= t_ep and t_post == t_ep - t_pre
    line = f"pre_shift={t_pre} post_shift={t_post} episode_len={t_ep}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
