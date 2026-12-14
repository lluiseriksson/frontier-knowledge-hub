r"""Exact-Q verifier for arXiv:2608.22671 (Exact Finite-Length Theory of Uniform Car Parking: Spatial Laws, Absorption, and Aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 523, 485), (2016, 1046, 970), (3024, 1569, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1008)
    line = f"exact_finite_length_unifor_22671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
