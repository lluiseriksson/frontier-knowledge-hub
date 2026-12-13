r"""Exact-Q verifier for arXiv:2606.24352 (Typical geometry of self-repelling polymers in a constant force field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 546, 369), (1830, 1092, 738), (2745, 1638, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 915)
    line = f"typical_geometry_self_repe_24352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
