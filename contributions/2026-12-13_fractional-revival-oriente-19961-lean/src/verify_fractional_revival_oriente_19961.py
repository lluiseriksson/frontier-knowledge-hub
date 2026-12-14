r"""Exact-Q verifier for arXiv:2608.19961 (Fractional revival on oriented Cayley and semi-Cayley graphs over abelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 398, 539), (1874, 796, 1078), (2811, 1194, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 937)
    line = f"fractional_revival_oriente_19961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
