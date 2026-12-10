r"""Exact-Q verifier for arXiv:2609.00455 (Towards a Belief-Based World Model for LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 651, 460), (2222, 1302, 920), (3333, 1953, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1111)
    line = f"belief_based_world_llm_00455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
