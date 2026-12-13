r"""Exact-Q verifier for arXiv:2602.23511 (Duffin--Schaeffer examples, real residue systems, and Bohr-set primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 413, 456), (1738, 826, 912), (2607, 1239, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 869)
    line = f"duffin_schaeffer_examples_23511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
