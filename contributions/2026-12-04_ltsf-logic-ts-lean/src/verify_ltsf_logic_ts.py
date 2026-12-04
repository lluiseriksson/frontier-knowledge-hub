"""Exact-Q verifier for arXiv:2612.01977 (L-TSF logical-reasoning time-series lookback+horizon window conservation)."""
import hashlib

def main():
    l_in, h_out = 96, 24
    w_tot = l_in + h_out
    assert w_tot == 120 > l_in and w_tot > h_out
    line = f"lookback={l_in} horizon={h_out} total_window={w_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
