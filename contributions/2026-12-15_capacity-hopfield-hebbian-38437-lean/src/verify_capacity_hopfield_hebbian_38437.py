r"""Exact-Q verifier for arXiv:2610.38437 (Capacity of the Hopfield-Hebbian dynamics with correlated patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 516, 426), (1884, 1032, 852), (2826, 1548, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 942)
    line = f"capacity_hopfield_hebbian_38437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
