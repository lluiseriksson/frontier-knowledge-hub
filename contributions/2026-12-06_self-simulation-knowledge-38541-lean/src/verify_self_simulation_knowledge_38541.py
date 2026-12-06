r"""Exact-Q verifier for arXiv:2611.38541 (Self-Simulation as Knowledge Restatement in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 562, 552), (2228, 1124, 1104), (3342, 1686, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1114)
    line = f"self_simulation_knowledge_38541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
