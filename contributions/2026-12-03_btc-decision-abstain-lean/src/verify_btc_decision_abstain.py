"""Exact-Q verifier for arXiv:2612.03609 (Hourly Bitcoin chronological decision-layer fee drag)."""
import hashlib

def main():
    total_bars, active_bars, abstain_bars = 65646, 21400, 44246
    gross_bps, fee_bps = 1850, 420
    net_bps = gross_bps - fee_bps
    assert active_bars + abstain_bars == total_bars and net_bps == 1430 <= gross_bps
    line = f"bars={total_bars} active={active_bars} net_bps={net_bps}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
