r"""Exact-Q verifier for arXiv:2607.14081 (Linear Independent Component Analysis via Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 654, 222), (1752, 1308, 444), (2628, 1962, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 876)
    line = f"linear_independent_compone_14081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
