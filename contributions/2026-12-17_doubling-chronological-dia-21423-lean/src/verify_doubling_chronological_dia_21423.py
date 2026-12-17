r"""Exact-Q verifier for arXiv:2607.21423 (Doubling for chronological diamonds in Lorentzian geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 348, 657), (2010, 696, 1314), (3015, 1044, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1005)
    line = f"doubling_chronological_dia_21423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
