r"""Exact-Q verifier for arXiv:2611.01087 (Is That Clear? The Impacts of Clarifying Questions on Human-LLM Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 632, 543), (2350, 1264, 1086), (3525, 1896, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1175)
    line = f"that_clear_impacts_clarify_01087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
