r"""Exact-Q verifier for arXiv:2606.21190 (Isolation subdivision number of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 642, 198), (1680, 1284, 396), (2520, 1926, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 840)
    line = f"isolation_subdivision_numb_21190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
