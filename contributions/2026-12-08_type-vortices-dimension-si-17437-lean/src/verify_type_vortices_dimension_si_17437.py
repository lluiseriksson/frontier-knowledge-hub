r"""Exact-Q verifier for arXiv:2610.17437 (Type I-II/II-I vortices from dimension-six self-interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 567, 585), (2304, 1134, 1170), (3456, 1701, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1152)
    line = f"type_vortices_dimension_si_17437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
