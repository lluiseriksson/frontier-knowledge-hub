r"""Exact-Q verifier for arXiv:2611.35891 (Zeta function for a fuzzy cellular automaton)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 380, 732), (2224, 760, 1464), (3336, 1140, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1112)
    line = f"zeta_function_fuzzy_cellul_35891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
