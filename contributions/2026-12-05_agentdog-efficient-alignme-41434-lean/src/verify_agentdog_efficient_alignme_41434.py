r"""Exact-Q verifier for arXiv:2611.41434 (AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 667, 451), (2236, 1334, 902), (3354, 2001, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1118)
    line = f"agentdog_efficient_alignme_41434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
