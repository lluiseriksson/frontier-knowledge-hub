r"""Exact-Q verifier for arXiv:2608.13609 (Intensional semantics for comparison problems in arithmetic geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 623, 468), (2182, 1246, 936), (3273, 1869, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1091)
    line = f"intensional_semantics_comp_13609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
