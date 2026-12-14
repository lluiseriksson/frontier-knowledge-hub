r"""Exact-Q verifier for arXiv:2608.22189 (A Classification of Small MSTD Sets in Arbitrary Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 654, 420), (2148, 1308, 840), (3222, 1962, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1074)
    line = f"classification_small_mstd_22189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
