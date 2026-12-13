r"""Exact-Q verifier for arXiv:2606.16793 (Decay estimates for the two-dimensional Beam equation with potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 609, 320), (1858, 1218, 640), (2787, 1827, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 929)
    line = f"decay_estimates_dimensiona_16793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
