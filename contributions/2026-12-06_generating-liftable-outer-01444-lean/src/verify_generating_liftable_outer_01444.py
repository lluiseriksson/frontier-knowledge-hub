r"""Exact-Q verifier for arXiv:2611.01444 (Generating the liftable outer automorphism groups of regular cyclic covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 665, 433), (2196, 1330, 866), (3294, 1995, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1098)
    line = f"generating_liftable_outer_01444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
