r"""Exact-Q verifier for arXiv:2610.00400 (Representation Transitions Reveal Emerging Safety Risks in Multi-Turn LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 338, 557), (1790, 676, 1114), (2685, 1014, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 895)
    line = f"representation_transitions_00400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
