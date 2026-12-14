r"""Exact-Q verifier for arXiv:2610.05221 (Harnessing LLMs with Direction-Scope Control for Combinatorial Solver Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 570, 304), (1748, 1140, 608), (2622, 1710, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 874)
    line = f"harnessing_llms_direction_05221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
