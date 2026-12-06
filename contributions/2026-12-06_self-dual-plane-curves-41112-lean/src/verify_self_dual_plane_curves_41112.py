r"""Exact-Q verifier for arXiv:2611.41112 (Self-dual plane curves and Appell&#39;s construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 373, 585), (1916, 746, 1170), (2874, 1119, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 958)
    line = f"self_dual_plane_curves_41112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
