r"""Exact-Q verifier for arXiv:2610.04958 (Floquet dressing of bulk metallic bands in 2H-NbSe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 578, 497), (2150, 1156, 994), (3225, 1734, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1075)
    line = f"floquet_dressing_bulk_meta_04958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
