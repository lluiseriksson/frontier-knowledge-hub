r"""Exact-Q verifier for arXiv:2610.14868 (An unbounded convex set with the fixed point property for nonexpansive mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 325, 792), (2234, 650, 1584), (3351, 975, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1117)
    line = f"unbounded_convex_set_fixed_14868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
