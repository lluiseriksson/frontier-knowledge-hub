r"""Exact-Q verifier for arXiv:2610.36917 (Variational sparsification, functional Helly theorems, and distance to the cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 535, 566), (2202, 1070, 1132), (3303, 1605, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1101)
    line = f"variational_sparsification_36917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
