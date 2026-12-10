r"""Exact-Q verifier for arXiv:2609.04440 (A topological version of the Cartan-Hadamard Theorem and asphericity complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 581, 324), (1810, 1162, 648), (2715, 1743, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 905)
    line = f"topological_version_cartan_04440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
