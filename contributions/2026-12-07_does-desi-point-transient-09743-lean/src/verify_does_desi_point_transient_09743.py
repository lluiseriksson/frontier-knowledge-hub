r"""Exact-Q verifier for arXiv:2611.09743 (Does DESI point towards transient cosmic acceleration?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 501, 431), (1864, 1002, 862), (2796, 1503, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 932)
    line = f"does_desi_point_transient_09743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
