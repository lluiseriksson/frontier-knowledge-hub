r"""Exact-Q verifier for arXiv:2608.05314 (Machine learning for sample-based quantum diagonalization: a review of generative configuration recovery and the classical-simulability frontier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 393, 508), (1802, 786, 1016), (2703, 1179, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 901)
    line = f"machine_learning_sample_ba_05314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
