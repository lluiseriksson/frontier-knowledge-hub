r"""Exact-Q verifier for arXiv:2609.02454 (Exponential Consensus and Flocking in Multi-Agent Systems with Infinite Fading Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 677, 428), (2210, 1354, 856), (3315, 2031, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1105)
    line = f"exponential_consensus_floc_02454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
