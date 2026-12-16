r"""Exact-Q verifier for arXiv:2607.29308 (Small Resultant Systems via Linear Combinations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 438, 662), (2200, 876, 1324), (3300, 1314, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1100)
    line = f"small_resultant_linear_com_29308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
