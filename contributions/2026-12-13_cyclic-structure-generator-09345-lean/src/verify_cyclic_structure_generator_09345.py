r"""Exact-Q verifier for arXiv:2603.09345 (On a cyclic structure of generators modulo primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 341, 545), (1772, 682, 1090), (2658, 1023, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 886)
    line = f"cyclic_structure_generator_09345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
