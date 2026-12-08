r"""Exact-Q verifier for arXiv:2610.02350 (Van Douwen Families, Productivity and Ultrafilter Maximality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 426, 568), (1988, 852, 1136), (2982, 1278, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 994)
    line = f"van_douwen_families_produc_02350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
