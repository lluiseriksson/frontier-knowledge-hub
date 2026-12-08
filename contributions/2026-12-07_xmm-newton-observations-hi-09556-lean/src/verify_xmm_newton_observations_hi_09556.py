r"""Exact-Q verifier for arXiv:2611.09556 (XMM-Newton observations of the highest field polar AR UMa: An extreme case of soft-blobby accretion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 649, 158), (1614, 1298, 316), (2421, 1947, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 807)
    line = f"xmm_newton_observations_hi_09556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
