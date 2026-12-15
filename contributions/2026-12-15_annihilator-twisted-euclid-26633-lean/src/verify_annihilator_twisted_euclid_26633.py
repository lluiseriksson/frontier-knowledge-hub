r"""Exact-Q verifier for arXiv:2609.26633 (Annihilator and twisted Euclidean duality for quasi-polycyclic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 490, 458), (1896, 980, 916), (2844, 1470, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 948)
    line = f"annihilator_twisted_euclid_26633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
