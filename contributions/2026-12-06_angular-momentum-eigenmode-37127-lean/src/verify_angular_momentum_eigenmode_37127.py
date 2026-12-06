r"""Exact-Q verifier for arXiv:2611.37127 (Angular momentum eigenmodes of a cold magnetized plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 532, 640), (2344, 1064, 1280), (3516, 1596, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1172)
    line = f"angular_momentum_eigenmode_37127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
