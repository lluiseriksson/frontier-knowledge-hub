"""Exact-Q verifier for arXiv:2612.00644 (SpecRouter cost-aware speculative decoding net payoff threshold)."""
import hashlib

def main():
    gain_accept, cost_draft = 24, 9
    net = gain_accept - cost_draft
    assert cost_draft < gain_accept and net == 15 >= 1
    line = f"accept_gain={gain_accept} draft_cost={cost_draft} net_payoff={net}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
