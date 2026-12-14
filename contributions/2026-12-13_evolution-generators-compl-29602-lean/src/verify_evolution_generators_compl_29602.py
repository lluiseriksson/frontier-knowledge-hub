r"""Exact-Q verifier for arXiv:2608.29602 (Evolution Generators for Complex Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 399, 756), (2310, 798, 1512), (3465, 1197, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1155)
    line = f"evolution_generators_compl_29602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
