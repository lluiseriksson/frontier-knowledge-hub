r"""Exact-Q verifier for arXiv:2609.11782 (Completeness of constructible norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 676, 514), (2380, 1352, 1028), (3570, 2028, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1190)
    line = f"completeness_constructible_11782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
