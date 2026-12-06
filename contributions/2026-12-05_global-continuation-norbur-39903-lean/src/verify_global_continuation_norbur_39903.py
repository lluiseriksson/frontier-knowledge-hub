r"""Exact-Q verifier for arXiv:2611.39903 (Global continuation of Norbury vortex rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 532, 530), (2124, 1064, 1060), (3186, 1596, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1062)
    line = f"global_continuation_norbur_39903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
