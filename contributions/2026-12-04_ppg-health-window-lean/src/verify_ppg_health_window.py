"""Exact-Q verifier for arXiv:2612.01357 (Smartphone PPG foundation model fixed-window sample partitioning)."""
import hashlib

def main():
    n_samples, win = 1500, 300
    n_win, rem = divmod(n_samples, win)
    assert n_win == 5 and rem == 0 and win * n_win + rem == n_samples
    line = f"ppg_samples={n_samples} win_len={win} windows={n_win} rem={rem}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
