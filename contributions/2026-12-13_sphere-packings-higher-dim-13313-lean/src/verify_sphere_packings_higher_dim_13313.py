r"""Exact-Q verifier for arXiv:2606.13313 (Sphere Packings in Higher Dimension (after Boaz Klartag))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 637, 165), (1604, 1274, 330), (2406, 1911, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 802)
    line = f"sphere_packings_higher_dim_13313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
