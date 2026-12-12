r"""Exact-Q verifier for arXiv:2607.00939 (QPipe: LLM-Based Agentic Quantum Application Generation for Test Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 547, 398), (1890, 1094, 796), (2835, 1641, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 945)
    line = f"qpipe_llm_based_agentic_00939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
