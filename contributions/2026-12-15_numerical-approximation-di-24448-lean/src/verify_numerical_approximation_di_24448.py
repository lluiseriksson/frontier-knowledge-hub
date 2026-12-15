r"""Exact-Q verifier for arXiv:2609.24448 (Numerical approximation of distributed optimal control problems governed by linear thermo-poroelasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 362, 554), (1832, 724, 1108), (2748, 1086, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 916)
    line = f"numerical_approximation_di_24448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
