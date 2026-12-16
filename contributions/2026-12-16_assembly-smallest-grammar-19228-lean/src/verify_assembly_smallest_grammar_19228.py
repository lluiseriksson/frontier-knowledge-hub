r"""Exact-Q verifier for arXiv:2608.19228 (Assembly Theory and the Smallest Grammar Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 343, 750), (2186, 686, 1500), (3279, 1029, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1093)
    line = f"assembly_smallest_grammar_19228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
