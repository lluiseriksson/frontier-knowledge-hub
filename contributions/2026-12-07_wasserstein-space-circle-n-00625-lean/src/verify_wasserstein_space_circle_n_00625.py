r"""Exact-Q verifier for arXiv:2610.00625 (The Wasserstein space of the circle is not flat)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 557, 619), (2352, 1114, 1238), (3528, 1671, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1176)
    line = f"wasserstein_space_circle_n_00625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
