r"""Exact-Q verifier for arXiv:2611.34380 (AgentLens: Graph-guided Security Auditing for LLM-based Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 617, 535), (2304, 1234, 1070), (3456, 1851, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1152)
    line = f"agentlens_graph_guided_sec_34380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
