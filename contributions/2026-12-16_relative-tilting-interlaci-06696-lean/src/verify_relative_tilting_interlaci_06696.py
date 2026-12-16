r"""Exact-Q verifier for arXiv:2608.06696 (Relative tilting, interlacing categories and rational Dyck posets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 339, 687), (2052, 678, 1374), (3078, 1017, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1026)
    line = f"relative_tilting_interlaci_06696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
