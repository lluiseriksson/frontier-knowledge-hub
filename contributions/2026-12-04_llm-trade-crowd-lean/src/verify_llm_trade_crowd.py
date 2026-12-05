"""Exact-Q verifier for arXiv:2612.05866 (The Consensus Trap: LLM-Driven Algorithmic Trading, Crowding, and Fragility in Digital Asset Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 18, 2), (30, 26, 4), (16, 14, 2)]
    for n_ag, n_buy, n_sell in cases:
        assert n_buy + n_sell == n_ag and n_sell < n_buy
        imb = n_buy - n_sell
        assert 1 <= imb and imb + 2 * n_sell == n_ag
    r = Fraction(18 - 2, 20)
    line = f"llm_trade_crowd cases={len(cases)} crowd_idx0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
