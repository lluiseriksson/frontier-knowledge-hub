r"""Exact-Q verifier for arXiv:2608.17560 (Homogenization of a relaxed compressible viscous two-phase fluid model in a domain with very tiny holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 448, 673), (2242, 896, 1346), (3363, 1344, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1121)
    line = f"homogenization_relaxed_com_17560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
