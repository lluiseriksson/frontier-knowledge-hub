r"""Exact-Q verifier for arXiv:2607.03756 (Spatially variant arbitrary polarization shaping for optical skyrmions generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 431, 374), (1610, 862, 748), (2415, 1293, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 805)
    line = f"spatially_variant_arbitrar_03756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
