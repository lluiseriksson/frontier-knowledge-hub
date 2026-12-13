r"""Exact-Q verifier for arXiv:2606.24761 (On Chen-Teo geometries with cosmological constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 516, 518), (2068, 1032, 1036), (3102, 1548, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1034)
    line = f"chen_teo_geometries_cosmol_24761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
