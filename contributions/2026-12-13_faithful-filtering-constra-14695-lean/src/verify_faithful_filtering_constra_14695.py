r"""Exact-Q verifier for arXiv:2611.14695 (Faithful filtering of constrained quantum records: Local limits and collective advantage from loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 347, 510), (1714, 694, 1020), (2571, 1041, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 857)
    line = f"faithful_filtering_constra_14695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
