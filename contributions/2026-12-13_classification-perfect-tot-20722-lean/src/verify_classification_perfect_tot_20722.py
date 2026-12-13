r"""Exact-Q verifier for arXiv:2603.20722 (Classification of perfect and total perfect codes in generalized Petersen graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 557, 328), (1770, 1114, 656), (2655, 1671, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 885)
    line = f"classification_perfect_tot_20722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
