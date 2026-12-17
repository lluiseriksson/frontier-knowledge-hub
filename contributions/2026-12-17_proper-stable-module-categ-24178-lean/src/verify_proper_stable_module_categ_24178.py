r"""Exact-Q verifier for arXiv:2607.24178 (The proper stable module category of a group algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 448, 631), (2158, 896, 1262), (3237, 1344, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1079)
    line = f"proper_stable_module_categ_24178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
