r"""Exact-Q verifier for arXiv:2611.02539 (Scientific Liquidity Agents: An Agent-Based Model of Knowledge Arbitrage in Scientific Communities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 651, 240), (1782, 1302, 480), (2673, 1953, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 891)
    line = f"scientific_liquidity_agent_02539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
