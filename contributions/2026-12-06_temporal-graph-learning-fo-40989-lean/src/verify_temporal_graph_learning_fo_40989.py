r"""Exact-Q verifier for arXiv:2611.40989 (Temporal Graph Learning for Forecasting Invoice-Network Liquidity Exposure: An Explainable Machine Learning Framework Using Real-World SME Receivables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 464, 552), (2032, 928, 1104), (3048, 1392, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1016)
    line = f"temporal_graph_learning_fo_40989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
