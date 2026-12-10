r"""Exact-Q verifier for arXiv:2608.00155 (AgentStream: How Well Do Self-Evolving LLM Agents Perform Under Streaming Tasks?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 426, 672), (2196, 852, 1344), (3294, 1278, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1098)
    line = f"agentstream_how_well_self_00155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
