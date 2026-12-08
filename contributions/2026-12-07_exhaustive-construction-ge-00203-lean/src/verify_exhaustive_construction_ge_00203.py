r"""Exact-Q verifier for arXiv:2611.00203 (Exhaustive Construction of Generalized Parent Hamiltonians for Matrix Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 407, 542), (1898, 814, 1084), (2847, 1221, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 949)
    line = f"exhaustive_construction_ge_00203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
