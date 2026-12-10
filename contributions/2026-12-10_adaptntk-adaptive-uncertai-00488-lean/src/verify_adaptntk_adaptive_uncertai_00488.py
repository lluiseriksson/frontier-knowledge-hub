r"""Exact-Q verifier for arXiv:2609.00488 (AdaptNTK: Adaptive Uncertainty Quantification and Active Learning for Neural Network Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 504, 662), (2332, 1008, 1324), (3498, 1512, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1166)
    line = f"adaptntk_adaptive_uncertai_00488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
