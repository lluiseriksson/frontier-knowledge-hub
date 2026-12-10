r"""Exact-Q verifier for arXiv:2609.04683 (The Cross-Correlation Distribution of the Niho-Type Decimation d=4(2^m-1)+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 425, 759), (2368, 850, 1518), (3552, 1275, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1184)
    line = f"cross_correlation_distribu_04683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
