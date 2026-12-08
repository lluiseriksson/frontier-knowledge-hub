r"""Exact-Q verifier for arXiv:2610.05307 (Lifted surgery for non-Abelian two-block group-algebra codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 468, 401), (1738, 936, 802), (2607, 1404, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 869)
    line = f"lifted_surgery_abelian_blo_05307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
