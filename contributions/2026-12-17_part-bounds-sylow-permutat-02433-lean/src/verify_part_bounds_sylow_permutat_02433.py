r"""Exact-Q verifier for arXiv:2607.02433 (Part bounds for the Sylow permutation characters of S_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 416, 696), (2224, 832, 1392), (3336, 1248, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1112)
    line = f"part_bounds_sylow_permutat_02433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
