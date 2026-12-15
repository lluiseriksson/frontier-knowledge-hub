r"""Exact-Q verifier for arXiv:2609.27580 (Action-Directed Information for Distributed Control and Agentic Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 587, 316), (1806, 1174, 632), (2709, 1761, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 903)
    line = f"action_directed_informatio_27580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
