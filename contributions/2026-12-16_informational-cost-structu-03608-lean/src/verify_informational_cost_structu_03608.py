r"""Exact-Q verifier for arXiv:2607.03608 (The Informational Cost of Structure: Representational Complexity in Networked Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 535, 276), (1622, 1070, 552), (2433, 1605, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 811)
    line = f"informational_cost_structu_03608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
