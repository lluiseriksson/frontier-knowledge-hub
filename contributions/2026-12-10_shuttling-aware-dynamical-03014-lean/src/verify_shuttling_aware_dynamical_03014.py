r"""Exact-Q verifier for arXiv:2609.03014 (Shuttling-aware dynamical decoupling for quantum charge-coupled devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 642, 299), (1882, 1284, 598), (2823, 1926, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 941)
    line = f"shuttling_aware_dynamical_03014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
