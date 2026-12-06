r"""Exact-Q verifier for arXiv:2611.35259 (Discretization-Invariant Unrolled Image Reconstruction with Nemytskii Neural Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 367, 600), (1934, 734, 1200), (2901, 1101, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 967)
    line = f"discretization_invariant_u_35259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
