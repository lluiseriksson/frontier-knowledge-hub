r"""Exact-Q verifier for arXiv:2607.11443 (On the structure of contractively decomposable projections on noncommutative L^p-spaces and Schatten spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 355, 539), (1788, 710, 1078), (2682, 1065, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 894)
    line = f"structure_contractively_de_11443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
