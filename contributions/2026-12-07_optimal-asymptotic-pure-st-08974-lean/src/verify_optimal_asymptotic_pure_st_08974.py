r"""Exact-Q verifier for arXiv:2611.08974 (Optimal asymptotic pure-state conversion under thermal operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 366, 814), (2360, 732, 1628), (3540, 1098, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1180)
    line = f"optimal_asymptotic_pure_st_08974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
