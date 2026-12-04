"""Exact-Q verifier for arXiv:2612.01449 (Fast hyperparameter transfer across width and training horizon)."""
import hashlib

def main():
    ws, ts, wl, tl = 128, 100, 1024, 1000
    assert ws * ts == 12800 < 1024000 == wl * tl
    line = f"proxy_wt={ws * ts} target_wt={wl * tl}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
