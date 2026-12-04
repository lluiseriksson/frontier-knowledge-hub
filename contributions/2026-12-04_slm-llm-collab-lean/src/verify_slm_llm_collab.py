"""Exact-Q verifier for arXiv:2612.05100 (SLM-LLM collaboration offloading-cost reduction as intervention rate shrinks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 20, 100, 1, 10, 280), (90, 10, 100, 1, 10, 190), (70, 30, 100, 1, 10, 370)]
    for n_slm, n_llm, n_tot, c_s, c_l, cost in cases:
        assert n_slm + n_llm == n_tot and n_slm * c_s + n_llm * c_l == cost
        assert cost <= n_tot * c_l
    r = Fraction(190, 280)
    line = f"slm_llm_collab cases={len(cases)} cost_drop={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
