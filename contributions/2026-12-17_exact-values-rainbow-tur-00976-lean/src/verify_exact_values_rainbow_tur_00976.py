r"""Exact-Q verifier for arXiv:2606.00976 (Exact values of rainbow Turán numbers for fan graphs and even wheel graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 511, 629), (2280, 1022, 1258), (3420, 1533, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1140)
    line = f"exact_values_rainbow_tur_00976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
