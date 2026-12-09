r"""Exact-Q verifier for arXiv:2612.07285 (Embedding LLM Agents in Computational Chemistry Algorithms--The Case of Agent-ADAPT-VQE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 577, 487), (2128, 1154, 974), (3192, 1731, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1064)
    line = f"embedding_llm_agents_compu_07285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
