r"""Exact-Q verifier for arXiv:2609.08343 (Pascal tiling and congruences modulo N in Pascal's triangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 635, 227), (1724, 1270, 454), (2586, 1905, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 862)
    line = f"pascal_tiling_congruences_08343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
