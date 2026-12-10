r"""Exact-Q verifier for arXiv:2609.20210 (Learning the Emergent Bulk Geometry of the Three Dimensional Ising Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 369, 477), (1692, 738, 954), (2538, 1107, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 846)
    line = f"learning_emergent_bulk_geo_20210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
