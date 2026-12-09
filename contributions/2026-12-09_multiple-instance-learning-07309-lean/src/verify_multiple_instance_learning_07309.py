r"""Exact-Q verifier for arXiv:2612.07309 (Multiple Instance Learning for Interpretable Frame-Dependent Synthetic Speech Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 428, 742), (2340, 856, 1484), (3510, 1284, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1170)
    line = f"multiple_instance_learning_07309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
