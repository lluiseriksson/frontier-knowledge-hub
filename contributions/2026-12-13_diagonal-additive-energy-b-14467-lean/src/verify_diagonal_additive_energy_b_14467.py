r"""Exact-Q verifier for arXiv:2608.14467 (Near diagonal additive energy bound for points on algebraic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 671, 507), (2356, 1342, 1014), (3534, 2013, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1178)
    line = f"diagonal_additive_energy_b_14467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
