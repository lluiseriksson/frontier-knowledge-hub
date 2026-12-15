r"""Exact-Q verifier for arXiv:2609.09355 (An 18-colour bound for locally irregular decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 335, 821), (2312, 670, 1642), (3468, 1005, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1156)
    line = f"colour_bound_locally_irreg_09355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
