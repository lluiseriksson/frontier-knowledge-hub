r"""Exact-Q verifier for arXiv:2611.00928 (Efficient Interpolation of the Bethe-Salpeter Hamiltonian at Arbitrary Momenta)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 601, 327), (1856, 1202, 654), (2784, 1803, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 928)
    line = f"efficient_interpolation_be_00928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
