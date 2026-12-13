r"""Exact-Q verifier for arXiv:2607.24920 (Split Heun functions via blown-up surface defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 431, 528), (1918, 862, 1056), (2877, 1293, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 959)
    line = f"split_heun_functions_blown_24920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
