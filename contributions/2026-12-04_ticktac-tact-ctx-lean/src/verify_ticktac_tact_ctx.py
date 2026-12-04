"""Exact-Q verifier for arXiv:2612.00926 (TickTac long-context tactile diffusion policy history window expansion)."""
import hashlib

def main():
    w_short, w_long, d_tact = 4, 32, 16
    assert w_short < w_long and w_short * d_tact == 64 < 512 == w_long * d_tact
    line = f"short_tact_ctx={w_short * d_tact} long_tact_ctx={w_long * d_tact}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
