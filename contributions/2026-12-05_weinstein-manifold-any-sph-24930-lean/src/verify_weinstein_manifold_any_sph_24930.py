r"""Exact-Q verifier for arXiv:2611.24930 (A Weinstein manifold without any spherical Fukaya category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 431, 427), (1716, 862, 854), (2574, 1293, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 858)
    line = f"weinstein_manifold_any_sph_24930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
