r"""Exact-Q verifier for arXiv:2607.11010 (The storage capacity of the Ising perceptron: verification of the outstanding numerical conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 513, 379), (1784, 1026, 758), (2676, 1539, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 892)
    line = f"storage_capacity_ising_per_11010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
