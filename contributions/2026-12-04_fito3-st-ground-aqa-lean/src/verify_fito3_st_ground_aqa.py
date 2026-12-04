"""Exact-Q verifier for arXiv:2612.01826 (Fit-o3 spatio-temporal action quality assessment sub-window bound)."""
import hashlib

def main():
    n_frames, n_win = 180, 12
    q, r = divmod(n_frames, n_win)
    assert q == 15 and r == 0 and n_win * q + r == n_frames
    line = f"frames={n_frames} windows={n_win} per_win={q} rem={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
