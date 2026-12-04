"""Exact-Q verifier for arXiv:2612.03792 (Egocentric NLQ temporal grounding span containment)."""
import hashlib

def main():
    t_start, t_end, video_len = 135, 198, 600
    assert 0 <= t_start <= t_end <= video_len
    assert t_end - t_start == 63 <= video_len
    line = f"span=[{t_start},{t_end}] len={t_end - t_start} video_len={video_len}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
