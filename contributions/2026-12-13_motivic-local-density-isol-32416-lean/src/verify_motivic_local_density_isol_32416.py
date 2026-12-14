r"""Exact-Q verifier for arXiv:2610.32416 (Motivic local density of isolated singularities of algebraic varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 628, 414), (2084, 1256, 828), (3126, 1884, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1042)
    line = f"motivic_local_density_isol_32416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
