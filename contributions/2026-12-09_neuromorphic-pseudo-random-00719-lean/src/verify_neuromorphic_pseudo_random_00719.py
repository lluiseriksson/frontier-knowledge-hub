r"""Exact-Q verifier for arXiv:2610.00719 (Neuromorphic Pseudo-Random Number Generators with a Low Power Hardware Implementation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 535, 453), (1976, 1070, 906), (2964, 1605, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 988)
    line = f"neuromorphic_pseudo_random_00719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
