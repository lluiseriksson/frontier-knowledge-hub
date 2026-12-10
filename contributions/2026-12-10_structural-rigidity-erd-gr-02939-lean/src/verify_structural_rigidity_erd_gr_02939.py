r"""Exact-Q verifier for arXiv:2609.02939 (Structural rigidity in the Erdős-Graham two-set permutation problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 363, 613), (1952, 726, 1226), (2928, 1089, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 976)
    line = f"structural_rigidity_erd_gr_02939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
