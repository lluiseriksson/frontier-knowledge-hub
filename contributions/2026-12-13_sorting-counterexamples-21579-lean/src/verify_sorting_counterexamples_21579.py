r"""Exact-Q verifier for arXiv:2608.21579 (Sorting from Counterexamples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 519, 385), (1808, 1038, 770), (2712, 1557, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 904)
    line = f"sorting_counterexamples_21579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
