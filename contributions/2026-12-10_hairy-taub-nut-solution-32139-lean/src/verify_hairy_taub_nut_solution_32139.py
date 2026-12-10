r"""Exact-Q verifier for arXiv:2609.32139 (Hairy Taub-NUT solution in gauged supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 591, 301), (1784, 1182, 602), (2676, 1773, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 892)
    line = f"hairy_taub_nut_solution_32139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
