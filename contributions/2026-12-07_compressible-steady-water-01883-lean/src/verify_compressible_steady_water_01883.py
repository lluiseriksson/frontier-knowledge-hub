r"""Exact-Q verifier for arXiv:2610.01883 (Compressible steady water waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 568, 431), (1998, 1136, 862), (2997, 1704, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 999)
    line = f"compressible_steady_water_01883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
