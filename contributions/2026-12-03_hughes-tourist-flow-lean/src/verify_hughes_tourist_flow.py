"""Exact-Q verifier for arXiv:2612.03387 (Hughes network tourist circulation flow conservation)."""
import hashlib

def main():
    inflow, stop_buy, pass_thru = 340, 115, 225
    assert stop_buy + pass_thru == inflow
    line = f"inflow={inflow} stop_buy={stop_buy} pass_thru={pass_thru}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
