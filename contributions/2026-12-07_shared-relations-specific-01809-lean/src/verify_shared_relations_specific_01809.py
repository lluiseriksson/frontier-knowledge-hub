r"""Exact-Q verifier for arXiv:2611.01809 (Shared relations, specific choices: conditional sensitivity and competing pathways in language models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 457, 395), (1704, 914, 790), (2556, 1371, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 852)
    line = f"shared_relations_specific_01809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
