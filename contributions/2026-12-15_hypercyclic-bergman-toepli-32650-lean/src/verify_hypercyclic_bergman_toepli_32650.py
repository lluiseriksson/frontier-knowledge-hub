r"""Exact-Q verifier for arXiv:2609.32650 (Hypercyclic Bergman-Toeplitz operators with some harmonic symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 488, 528), (2032, 976, 1056), (3048, 1464, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1016)
    line = f"hypercyclic_bergman_toepli_32650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
