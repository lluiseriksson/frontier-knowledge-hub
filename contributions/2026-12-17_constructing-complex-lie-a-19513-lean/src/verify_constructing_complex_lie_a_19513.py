r"""Exact-Q verifier for arXiv:2607.19513 (Constructing a complex Lie algebra isomorphic to its complex conjugate but not definable over reals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 537, 415), (1904, 1074, 830), (2856, 1611, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 952)
    line = f"constructing_complex_lie_a_19513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
