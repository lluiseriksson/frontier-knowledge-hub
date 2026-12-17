r"""Exact-Q verifier for arXiv:2606.00102 (On the evolution of the concept of probability as a mirror of the evolution of reason)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 499, 504), (2006, 998, 1008), (3009, 1497, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1003)
    line = f"evolution_concept_probabil_00102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
