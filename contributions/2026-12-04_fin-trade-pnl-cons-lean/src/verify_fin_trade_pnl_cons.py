"""Exact-Q verifier for arXiv:2612.01126 (Multimodal financial LLM trading agent exact cash+equity PnL accounting)."""
import hashlib

def main():
    nav0, pnl1, pnl2, fee = 10000, 450, -120, 30
    nav2 = nav0 + pnl1 + pnl2 - fee
    assert nav2 == 10300 and nav2 - nav0 == pnl1 + pnl2 - fee == 300
    line = f"nav0={nav0} nav2={nav2} net_pnl={nav2 - nav0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
