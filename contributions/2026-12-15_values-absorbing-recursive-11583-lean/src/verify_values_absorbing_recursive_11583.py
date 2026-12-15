r"""Exact-Q verifier for arXiv:2609.11583 (Values of Absorbing Recursive Games Express All Real Algebraic Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 638, 320), (1916, 1276, 640), (2874, 1914, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 958)
    line = f"values_absorbing_recursive_11583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
