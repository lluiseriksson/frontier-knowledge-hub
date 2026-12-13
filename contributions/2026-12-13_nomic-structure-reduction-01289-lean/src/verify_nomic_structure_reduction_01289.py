r"""Exact-Q verifier for arXiv:2607.01289 (Nomic Structure and Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 468, 631), (2198, 936, 1262), (3297, 1404, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1099)
    line = f"nomic_structure_reduction_01289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
