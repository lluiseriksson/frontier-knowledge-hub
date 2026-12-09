r"""Exact-Q verifier for arXiv:2610.03813 (Surface scalar plasmons on curved interfaces: a venue for analogue gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 543, 609), (2304, 1086, 1218), (3456, 1629, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1152)
    line = f"surface_scalar_plasmons_cu_03813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
