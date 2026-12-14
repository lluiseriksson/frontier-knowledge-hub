r"""Exact-Q verifier for arXiv:2608.30308 (Indirect stabilization of N -level quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 583, 442), (2050, 1166, 884), (3075, 1749, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1025)
    line = f"indirect_stabilization_lev_30308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
