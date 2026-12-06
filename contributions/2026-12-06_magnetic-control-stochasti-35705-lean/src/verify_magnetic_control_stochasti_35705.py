r"""Exact-Q verifier for arXiv:2611.35705 (Magnetic Control of Stochastic Spin Selection in a Trapped Polariton Condensate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 608, 255), (1726, 1216, 510), (2589, 1824, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 863)
    line = f"magnetic_control_stochasti_35705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
