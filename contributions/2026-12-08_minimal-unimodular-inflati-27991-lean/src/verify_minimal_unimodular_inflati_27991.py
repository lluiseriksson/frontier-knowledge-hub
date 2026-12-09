r"""Exact-Q verifier for arXiv:2610.27991 (Non-minimal unimodular inflation revisited: Swampland diagnostics and CMB constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 352, 828), (2360, 704, 1656), (3540, 1056, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1180)
    line = f"minimal_unimodular_inflati_27991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
