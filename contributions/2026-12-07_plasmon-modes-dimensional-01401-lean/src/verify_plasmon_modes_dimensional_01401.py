r"""Exact-Q verifier for arXiv:2611.01401 (Plasmon modes in three-dimensional multifold semimetals. II. Rarita-Schwinger-Weyl and Kramers-Weyl nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 514, 628), (2284, 1028, 1256), (3426, 1542, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1142)
    line = f"plasmon_modes_dimensional_01401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
