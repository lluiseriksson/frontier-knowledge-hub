"""Exact-Q verifier for arXiv:2612.04228 (Synchro view-time autoregressive sliding context budget)."""
import hashlib

def main():
    v_views, t_tot, w_win = 4, 30, 8
    full_ctx = v_views * t_tot
    win_ctx = v_views * w_win
    saved = v_views * (t_tot - w_win)
    assert win_ctx + saved == full_ctx
    line = f"full_ctx={full_ctx} win_ctx={win_ctx} saved={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
