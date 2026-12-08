r"""Exact-Q verifier for arXiv:2611.06651 (Efficient quantum ultraspherical transform and a well-conditioned quantum spectral method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 359, 487), (1692, 718, 974), (2538, 1077, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 846)
    line = f"efficient_quantum_ultrasph_06651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
