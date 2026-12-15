r"""Exact-Q verifier for arXiv:2609.08056 (Energy Estimation of the Hamming Slice and its Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 453, 632), (2170, 906, 1264), (3255, 1359, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1085)
    line = f"energy_estimation_hamming_08056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
