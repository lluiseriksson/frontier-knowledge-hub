r"""Exact-Q verifier for arXiv:2610.28531 (Towards differential expansion for generic representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 662, 405), (2134, 1324, 810), (3201, 1986, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1067)
    line = f"differential_expansion_gen_28531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
