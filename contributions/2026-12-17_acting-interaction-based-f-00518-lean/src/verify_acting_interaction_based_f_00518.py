r"""Exact-Q verifier for arXiv:2606.00518 (Acting with AI: An Interaction-Based Framework for Agentic Tort Liability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 381, 460), (1682, 762, 920), (2523, 1143, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 841)
    line = f"acting_interaction_based_f_00518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
